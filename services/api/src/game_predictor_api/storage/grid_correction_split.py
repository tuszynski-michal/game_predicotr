"""Own-game metadata adapter for exact correction splitting, without image I/O."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict
from typing import Any
from uuid import UUID

from sqlalchemy import text

from game_predictor_api.domain.grid_cell_content import content_capture_counts
from game_predictor_api.domain.grid_correction_incremental_split import solve_incremental_split
from game_predictor_api.domain.grid_correction_policy import (
    CORRECTION_POLICY,
    SCREEN_CORRECTION_POLICY,
)
from game_predictor_api.domain.grid_correction_split import (
    BUFFER_PHOTOS,
    ROLES,
    CorrectionSplitError,
    CorrectionSplitSource,
    _prepare,
    correction_data_availability,
    role_boards,
    solve_correction_split,
)
from game_predictor_api.domain.grid_detector_readiness import (
    MIN_DETECTOR_FULL_PHOTOS,
    detector_readiness,
)
from game_predictor_api.domain.grid_learning_material import (
    conflicting_groups,
    material_report,
    protect_excluded_neighborhoods,
    role_shortfalls,
)
from game_predictor_api.domain.grid_learning_reference import source_reference
from game_predictor_api.domain.grid_training_cohorts import GridCohortError, digest
from game_predictor_api.storage.grid_preparation_progress import report_preparation
from game_predictor_api.storage.grid_training_cohort_evidence import GridCohortEvidenceReader
from game_predictor_api.storage.grid_training_cohort_models import GridTrainingCohortModel
from game_predictor_api.storage.models import GameModel

CORRECTIONS_POLICY = CORRECTION_POLICY
_GANG_PHOTO_SEPARATION = "gang-distinct-attested-photos-v1"


def previously_used_train_boards(
    labels: list[dict[str, Any]], context: dict[str, Any], pixel_sha256: str
) -> int:
    """Keep exact revisions on a source; recognize unchanged targets on another copy."""

    def normalize_nodes(value: Any) -> Any:
        if isinstance(value, dict):
            return {key: normalize_nodes(item) for key, item in value.items()}
        if isinstance(value, list):
            return [normalize_nodes(item) for item in value]
        if isinstance(value, int | float) and not isinstance(value, bool):
            return 0.0 if value == 0 else float(value)
        return value

    def alias_key(label: dict[str, Any]) -> str:
        return digest({**label, "nodes": normalize_nodes(label.get("nodes"))})

    prior = context.get("usedTrainLabels", [])
    exact = {digest(label) for label in prior}
    existing_positions = {label.get("positionIndex") for label in prior}
    aliases = {alias_key(label) for label in context.get("usedTrainAliasLabels", [])}
    return sum(
        digest(label) in exact
        or (
            label.get("positionIndex") not in existing_positions
            and alias_key(
                {
                    "sourcePixelSha256": pixel_sha256,
                    "positionIndex": label["positionIndex"],
                    "nodes": label.get("nodes"),
                }
            )
            in aliases
        )
        for label in labels
    )


class GridCorrectionSplitPreparationError(GridCohortError):
    """Keep measured solver counts through the existing cohort error boundary."""

    def __init__(self, error: CorrectionSplitError) -> None:
        super().__init__(
            error.code, f"{error} Available photos: {error.photos}; boards: {error.boards}."
        )
        self.data_availability: dict[str, int | str] | None = None
        self.detector_readiness: dict[str, Any] | None = None
        if error.code in {"GRID_CORRECTION_SPLIT_MINIMA", "GRID_CORRECTION_SPLIT_INFEASIBLE"}:
            self.data_availability = correction_data_availability(
                error.photos,
                error.boards,
                "minima" if error.code == "GRID_CORRECTION_SPLIT_MINIMA" else "infeasible",
            )


def population(repo: Any, game: UUID, imports: list[str]) -> list[dict[str, Any]]:
    """The complete import population, including unlabelled buffer candidates."""
    rows = list(
        repo.session.execute(
            text("""
      SELECT to_jsonb(s) source, f.source_relative_path logical_name,
       EXISTS(SELECT 1 FROM recognized_boards pb JOIN image_review_items pr
        ON pr.game_id=pb.game_id AND pr.recognized_board_id=pb.id
        JOIN image_symbol_review_cells pc ON pc.game_id=pr.game_id AND pc.review_item_id=pr.id
        WHERE pb.game_id=s.game_id AND pb.source_image_id=s.id
         AND pc.recognized_board_id=pb.id AND pc.source_available=true
         AND pc.quality_issue='grid_issue'
         AND pc.geometry_revision=pb.geometry_revision) pending_correction,
       EXISTS(SELECT 1 FROM recognized_boards b WHERE b.game_id=s.game_id
        AND b.source_image_id=s.id AND b.approved_geometry_revision=b.geometry_revision
        AND b.geometry_approved_by IS NOT NULL AND b.geometry_approved_at IS NOT NULL
        AND b.geometry_approved_by NOT LIKE 'system:%'
        AND b.geometry_approved_by NOT LIKE 'worker:%') approved
      FROM source_images s LEFT JOIN image_import_job_files f
       ON f.game_id=s.game_id AND f.job_id=s.import_job_id
       AND f.file_execution_key=s.file_execution_key
      WHERE s.game_id=:game AND public.source_replacement_source_current_v1(
      s.game_id,s.id,s.checksum_sha256) AND s.import_job_id=ANY(CAST(:imports AS uuid[]))
      ORDER BY s.id"""),
            {"game": game, "imports": imports},
        ).mappings()
    )
    if {r["source"]["import_job_id"] for r in rows} != set(imports):
        raise GridCohortError("GRID_COHORT_SELECTION_UNAVAILABLE", "An import has no own sources.")
    revisions: dict[str, list[dict[str, Any]]] = defaultdict(list)
    bindings: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for row in repo.session.execute(
        text("""
      SELECT b.source_image_id,b.position_index,b.sequence_number,
       r.id revision_id,r.status,r.sequence_range_start,r.sequence_range_end,
       r.active_board_slots,r.sequence_attestation_checksum_sha256,
       r.source_checksum_sha256,r.normalized_pixel_checksum_sha256,
       r.normalization_adapter_version,r.oriented_width,r.oriented_height,r.coordinate_space
      FROM recognized_boards b JOIN source_images s
       ON s.game_id=b.game_id AND s.id=b.source_image_id
      LEFT JOIN image_source_geometry_revisions r
       ON r.game_id=b.game_id AND r.source_image_id=b.source_image_id
       AND r.id=b.source_geometry_revision_id
      WHERE b.game_id=:game AND s.import_job_id=ANY(CAST(:imports AS uuid[]))
      ORDER BY b.source_image_id,b.position_index"""),
        {"game": game, "imports": imports},
    ).mappings():
        key = str(row["source_image_id"])
        revisions[key].append(
            {
                k: str(v) if isinstance(v, UUID) else v
                for k, v in row.items()
                if k not in ("source_image_id", "position_index", "sequence_number")
            }
        )
        bindings[key].append((row["position_index"], row["sequence_number"]))
    return [
        {
            "source": r["source"],
            "logicalName": r["logical_name"] or "",
            "approved": r["approved"],
            "pendingCorrection": r["pending_correction"],
            "revisions": revisions[r["source"]["id"]],
            "bindings": bindings[r["source"]["id"]],
        }
        for r in rows
    ]


def population_sha(rows: list[dict[str, Any]]) -> str:
    """Only identity/order facts; symbol edits and unrelated status are not chronology."""
    return digest(
        [
            {
                "source": {
                    k: row["source"].get(k)
                    for k in (
                        "id",
                        "import_job_id",
                        "checksum_sha256",
                        "normalized_pixel_checksum_sha256",
                        "relative_path",
                        "oriented_width",
                        "oriented_height",
                        "coordinate_space",
                        "normalization_adapter_version",
                    )
                },
                "logicalName": row["logicalName"],
                "attestations": [
                    {
                        **{k: v for k, v in revision.items() if k not in ("revision_id", "status")},
                        "active": bool(revision["revision_id"])
                        and revision["status"] != "reverted",
                    }
                    for revision in row["revisions"]
                ],
                "bindings": row["bindings"],
            }
            for row in rows
        ]
    )


def contexts(
    repo: Any, game: UUID, ids: list[str], *, incremental: bool = True, purpose_aware: bool = False
) -> dict[str, dict[str, Any]]:
    result = {}
    context_version = 3 if purpose_aware else 2 if incremental else 1
    for offset in range(0, len(ids), 200):
        report_preparation("recording_context", offset, len(ids))
        values = repo.session.scalar(
            text(
                f"SELECT public.recording_photo_context_v{context_version}"
                "(:game,CAST(:ids AS uuid[]))"
            ),
            {"game": game, "ids": ids[offset : offset + 200]},
        )
        result.update({item["sourceId"]: item for item in values})
    if set(result) != set(ids):
        raise GridCohortError("GRID_CORRECTION_CONTEXT_MISSING", "Source registry context differs.")
    return result


def _inherits_gang_photo_separation(
    repo: Any,
    game: UUID,
    imports: list[str],
    rows: list[dict[str, Any]],
    base_cohort_id: UUID,
) -> bool:
    cohort = repo.session.get(GridTrainingCohortModel, (game, base_cohort_id))
    if cohort is None or cohort.status != "frozen":
        return False
    split = cohort.document.get("photoSplit") or {}
    return (
        split.get("photoSeparation") == _GANG_PHOTO_SEPARATION
        and split.get("importIds") == imports
        and split.get("populationSha256") == population_sha(rows)
    )


def prepare_split(
    repo: Any,
    game: UUID,
    imports: list[str],
    deadline: Any,
    *,
    policy: str = CORRECTION_POLICY,
    mode: str | None = None,
    validation_assignments: dict[str, str] | None = None,
    validation_components: list[dict[str, Any]] | None = None,
    content_sampling: dict[str, Any] | None = None,
    private_from_scratch: bool = False,
    private_base_cohort_id: UUID | None = None,
) -> dict[str, Any]:
    rows = population(repo, game, imports)
    report_preparation("source_inventory", len(rows), len(rows))
    purpose_aware = policy == "application-grid-corrections-v4"
    screen = policy == SCREEN_CORRECTION_POLICY or (purpose_aware and mode == "screen+grid")
    incremental = purpose_aware or policy in (CORRECTION_POLICY, SCREEN_CORRECTION_POLICY)
    gang_photo_split = False
    if content_sampling is None and (
        (private_from_scratch and screen) or private_base_cohort_id is not None
    ):
        game_row = repo.session.get(GameModel, game)
        gang_photo_split = (
            game_row is not None
            and game_row.code == "gang"
            and (
                (private_from_scratch and screen)
                or (
                    private_base_cohort_id is not None
                    and _inherits_gang_photo_separation(
                        repo, game, imports, rows, private_base_cohort_id
                    )
                )
            )
        )
    buffer_photos = 0 if gang_photo_split else BUFFER_PHOTOS
    metadata = contexts(
        repo,
        game,
        [r["source"]["id"] for r in rows],
        incremental=incremental,
        purpose_aware=purpose_aware,
    )
    reader = GridCohortEvidenceReader(repo.session, repo.artifact_root)
    sources, pins = [], []
    target_nodes: dict[str, dict[int, Any]] = {}
    source_labels: dict[str, list[dict[str, Any]]] = {}
    references: dict[str, dict[str, Any]] = {}
    for index, row in enumerate(rows):
        report_preparation("geometry_evidence", index, len(rows))
        deadline.check(repo.session)
        source, revs = row["source"], row["revisions"]
        key = source["id"]
        if not source.get("normalized_pixel_checksum_sha256"):
            raise GridCohortError(
                "SOURCE_METADATA_MISSING", "Complete canonical identities before splitting imports."
            )
        valid = bool(revs) and all(
            r["revision_id"]
            and r["status"] != "reverted"
            and r["source_checksum_sha256"] == source["checksum_sha256"]
            and all(
                r[k] == source[k]
                for k in (
                    "normalized_pixel_checksum_sha256",
                    "normalization_adapter_version",
                    "oriented_width",
                    "oriented_height",
                    "coordinate_space",
                )
            )
            for r in revs
        )
        order_fields = (
            "sequence_range_start",
            "sequence_range_end",
            "active_board_slots",
            "sequence_attestation_checksum_sha256",
        )
        valid = valid and all(all(r[k] == revs[0][k] for k in order_fields) for r in revs)
        first = revs[0] if valid else {}
        count = 0
        labels: list[dict[str, Any]] = []
        if row["approved"]:
            measured = reader.capture(
                game,
                UUID(key),
                index,
                {
                    "role": "TRAIN",
                    "qualification": "eligible",
                    "reasonCodes": [],
                    **(
                        {"learningReferenceBaseVersionId": content_sampling["baseVersionId"]}
                        if content_sampling and content_sampling.get("baseVersionId")
                        else {}
                    ),
                },
                "grid-only",
            )
            count = measured["boardEligibleCount"]
            labels = [p["label"] for p in measured["positions"] if p["label"] is not None]
            references[key] = source_reference(
                measured.get("learningReferences", []),
                content_sampling.get("baseVersionId") if content_sampling else None,
            )
        target_nodes[key] = {label["positionIndex"]: label["nodes"] for label in labels}
        source_labels[key] = labels
        context = metadata[key]
        roles = context["priorRoles"]
        if (
            incremental
            and not purpose_aware
            and (len(roles) > 1 or (not context["allowedRoles"] and roles != ["BUFFER"]))
        ):
            raise GridCohortError(
                "GRID_CORRECTION_PROTECTION_CONFLICT",
                "Conflicting or unspecified component protection requires review.",
            )
        sources.append(
            CorrectionSplitSource(
                source_id=key,
                import_id=source["import_job_id"],
                byte_sha256=source["checksum_sha256"],
                pixel_sha256=source["normalized_pixel_checksum_sha256"],
                logical_filename=row["logicalName"],
                eligible_boards=count,
                attested_start=first.get("sequence_range_start"),
                attested_end=first.get("sequence_range_end"),
                attested_slots=tuple(first.get("active_board_slots") or ()),
                attestation_checksum_sha256=first.get("sequence_attestation_checksum_sha256"),
                board_bindings=tuple(row["bindings"]),
                component_ids=tuple(context["componentIds"])
                + (tuple(context.get("aliasComponentIds", [])) if incremental else ()),
                allowed_roles=frozenset(context["allowedRoles"]),
                frozen_role=roles[0]
                if len(roles) == 1 and roles[0] in context["allowedRoles"]
                else None,
                frozen_buffer=roles == ["BUFFER"],
                pending_correction=row.get("pendingCorrection", False),
            )
        )
        pins.append(
            {
                "sourceId": key,
                "importId": source["import_job_id"],
                "sourceSha256": source["checksum_sha256"],
                "pixelSha256": source["normalized_pixel_checksum_sha256"],
                "registryProofSha256": context["proofSha256"],
                "componentIds": context["componentIds"],
                "eligibleBoards": count,
                **({"qualifiedLabelsSha256": digest(labels)} if screen or purpose_aware else {}),
                **(
                    {"pendingCorrection": row.get("pendingCorrection", False)}
                    if incremental
                    else {}
                ),
                **(
                    {
                        "usedTrainBoards": previously_used_train_boards(
                            labels, context, source["normalized_pixel_checksum_sha256"]
                        )
                    }
                    if incremental
                    else {}
                ),
                "rangeStart": first.get("sequence_range_start"),
                "rangeEnd": first.get("sequence_range_end"),
            }
        )
    all_sources = sources
    exclusions = conflicting_groups(sources, metadata) if purpose_aware else []
    sources, exclusions = protect_excluded_neighborhoods(sources, metadata, exclusions)
    excluded_ids = {key for group in exclusions for key in group["sourceIds"]}
    if excluded_ids:
        for pin in pins:
            if pin["sourceId"] in excluded_ids:
                pin.update(role=None, buffer=False, representative=False, newUseExcluded=True)
        if set(validation_assignments or {}) & excluded_ids:
            raise GridCohortError(
                "GRID_VALIDATION_EXCLUDED_COMPONENT",
                "A requested component is excluded from new use.",
            )
    learning_material = (
        material_report(all_sources, source_labels, exclusions) if purpose_aware else None
    )
    if purpose_aware:
        if validation_components is not None:
            from game_predictor_api.domain.grid_validation_purpose import (
                validation_component_choices,
            )

            validation_components.extend(
                choice
                for choice in validation_component_choices(sources, metadata)
                if not any(item["sourceId"] in excluded_ids for item in choice["sources"])
            )
        copies, _, _, _, _, _ = _prepare(tuple(sources))
        seen_labels: dict[tuple[str, int], Any] = {}
        for source in sources:
            if source.new_use_excluded:
                continue
            for position, nodes in target_nodes[source.source_id].items():
                alias_key = copies.find(source.source_id), position
                if alias_key in seen_labels and seen_labels[alias_key] != nodes:
                    raise GridCohortError(
                        "GRID_CALIBRATION_GT_ALIAS_CONFLICT",
                        "Copies have different current human geometry for the same target.",
                    )
                seen_labels[alias_key] = nodes
    content_selection = None
    if content_sampling is not None:
        if not purpose_aware:
            raise GridCohortError(
                "CONTENT_PURPOSE_POLICY_REQUIRED", "Content sampling requires v4."
            )
        from .grid_content_sampling import constrain_content_regression

        try:
            sources, content_selection = constrain_content_regression(
                repo,
                game,
                sources,
                {source.source_id: metadata[source.source_id] for source in sources},
                content_sampling,
                deadline,
                references=references,
            )
        except GridCohortError as error:
            error.learning_material = learning_material
            raise
    try:
        readiness = None
        if screen:
            _, _, _, _, deduplicated, _ = _prepare(tuple(sources))
            readiness = detector_readiness(list(deduplicated.values()))
            if readiness["fullPhotos"] < MIN_DETECTOR_FULL_PHOTOS:
                raise CorrectionSplitError(
                    "SCREEN_FULL_PHOTOS_REQUIRED",
                    "Screen TRAIN and selection require 15 full photos.",
                    photos=sum(n > 0 for n in deduplicated.values()),
                    boards=sum(deduplicated.values()),
                )
        solver_sources = sources
        if purpose_aware:
            from game_predictor_api.domain.grid_validation_purpose import (
                constrain_validation_sources,
            )

            solver_sources = constrain_validation_sources(sources, validation_assignments or {})
        solved = (
            solve_incremental_split(
                solver_sources,
                full_training=screen,
                include_partial_train=content_sampling is not None or private_from_scratch,
                buffer_photos=buffer_photos,
            )
            if incremental
            else solve_correction_split(sources)
        )
    except CorrectionSplitError as error:
        wrapped = GridCorrectionSplitPreparationError(error)
        wrapped.learning_material = (
            {**learning_material, "roleShortfalls": role_shortfalls(error.role_counts)}
            if learning_material is not None and error.role_counts
            else learning_material
        )
        if screen:
            wrapped.detector_readiness = readiness
            wrapped.data_availability = correction_data_availability(
                error.photos,
                error.boards,
                "minima" if error.code == "SCREEN_FULL_PHOTOS_REQUIRED" else "infeasible",
            )
        raise wrapped from error
    assignments = dict(solved.assignments)
    buffers = set(solved.buffers)
    representatives = set(solved.representative_sources)
    for pin in pins:
        if pin.get("newUseExcluded"):
            continue
        if (
            content_selection is not None
            and pin["sourceId"] in content_selection["excludedLegacyRegressionSourceIds"]
        ):
            pin["contentExcluded"] = True
            pin["eligibleBoards"] = 0
        pin.update(
            role=assignments[pin["sourceId"]],
            buffer=pin["sourceId"] in buffers,
            representative=pin["sourceId"] in representatives,
        )
        if screen:
            count = pin["eligibleBoards"]
            role = pin["role"]
            partial_train = bool(
                (content_selection is not None or private_from_scratch)
                and role == "TRAIN"
                and 0 < count < 9
            )
            pin.update(
                qualifiedBoards=count,
                eligibleBoards=count
                if partial_train
                else role_boards(count, ROLES.index(role), full_training=True)
                if role
                else 0,
                detectorExcluded=0 < count < 9 and role != "REGRESSION" and not partial_train,
                **({"geometryOnlyTraining": True} if partial_train else {}),
            )
    result: dict[str, Any] = {
        "schemaVersion": solved.schema_version,
        **(
            {"weightInitialization": "from_scratch", "independentGameId": str(game)}
            if private_from_scratch
            else {}
        ),
        "solverVersion": solved.solver_version,
        **({"photoSeparation": _GANG_PHOTO_SEPARATION} if gang_photo_split else {}),
        "sources": pins,
        "importIds": imports,
        "populationSha256": population_sha(rows),
        "importOrders": [asdict(order) for order in solved.import_orders],
        "roleCounts": [asdict(count) for count in solved.role_counts],
        "evidenceLevel": "photo-only",
        "limitations": list(solved.limitations),
        "objective": [solved.objective_numerator, solved.objective_denominator],
        **({"contentSampling": content_selection} if content_selection is not None else {}),
        **(
            {"detectorReadiness": detector_readiness(list(deduplicated.values()), pins)}
            if screen
            else {}
        ),
    }
    result = {**result, "sha256": digest(result)}
    if purpose_aware:
        from game_predictor_api.domain.grid_validation_purpose import refine_validation_purposes

        result = refine_validation_purposes(
            result,
            sources,
            metadata,
            validation_assignments or {},
            full_training=screen,
            buffer_photos=buffer_photos,
        )
    if content_selection is not None:
        from game_predictor_api.domain.grid_cell_content import ContentError

        from .grid_render_selection import select_a_render_contract

        try:
            contract = select_a_render_contract(
                repo.session, repo.artifact_root, game, result, target_nodes
            )
        except ContentError as error:
            raise GridCohortError(error.code, error.message) from error
        if contract is not None:
            result["contentSampling"] = {
                **result["contentSampling"],
                "evaluationContract": contract,
            }
            result["sha256"] = digest({k: v for k, v in result.items() if k != "sha256"})
        mapping = split_mapping(result)
        for ordinal, pin in enumerate(result["sources"]):
            deadline.check(repo.session)
            captured = reader.capture(
                game, UUID(pin["sourceId"]), ordinal, mapping[pin["sourceId"]], mode or "grid-only"
            )
            labels = [p["label"] for p in captured["positions"] if p["label"] is not None]
            pin.update(content_capture_counts(pin["eligibleBoards"], captured["positions"]))
            if pin.get("validationPurpose") == "A" and any(
                p["reason"] == "CONTENT_BLIND_A_REQUIRED" for p in captured["positions"]
            ):
                raise GridCohortError(
                    "CONTENT_BLIND_A_REQUIRED", "Re-label A in a frozen blind session."
                )
            pin["qualifiedLabelsSha256"] = digest(labels)
        result["sha256"] = digest({k: v for k, v in result.items() if k != "sha256"})
    if purpose_aware:
        result["sources"] = sorted(result["sources"], key=lambda pin: pin["sourceId"])
        result["learningMaterial"] = material_report(
            all_sources, source_labels, exclusions, result["sources"]
        )
        result["sha256"] = digest({k: v for k, v in result.items() if k != "sha256"})
    return result


def validate_population(
    repo: Any, game: UUID, split: dict[str, Any], *, for_freeze: bool = False
) -> None:
    rows = population(repo, game, split["importIds"])
    if population_sha(rows) != split["populationSha256"]:
        raise GridCohortError(
            "GRID_CORRECTION_POPULATION_CHANGED",
            "Source population or attested order changed; create a new preview.",
        )
    excluded = [pin for pin in split["sources"] if pin.get("newUseExcluded")]
    if excluded:
        # New aliases/sessions outside the selected imports are covered by the
        # registry closure, unlike a population-only fence. No historical row is edited.
        current = contexts(repo, game, [pin["sourceId"] for pin in excluded], purpose_aware=True)
        if any(
            current[pin["sourceId"]]["proofSha256"] != pin["registryProofSha256"]
            for pin in excluded
        ):
            raise GridCohortError(
                "GRID_CORRECTION_REGISTRY_CHANGED",
                "An excluded component changed; create a fresh preview.",
            )
    if for_freeze and split.get("schemaVersion") in (
        "grid-correction-split-v2",
        "grid-correction-split-v3",
        "grid-correction-split-v4",
    ):
        pending = {row["source"]["id"] for row in rows if row.get("pendingCorrection")}
        if any(
            item.get("pendingCorrection")
            and item["eligibleBoards"] == 0
            and item["role"] in ("VALIDATION", "REGRESSION")
            and item["sourceId"] not in pending
            for item in split["sources"]
        ):
            raise GridCohortError(
                "GRID_CORRECTION_RESERVE_CHANGED",
                "A proposed reserve is no longer awaiting correction.",
            )


def split_mapping(split: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        item["sourceId"]: {
            "sourceId": item["sourceId"],
            "role": item["role"],
            "groupId": None,
            "photoIdentity": item["sourceSha256"],
            "evidenceLevel": "photo-only",
            "qualification": "eligible"
            if item["role"] is not None
            and item["representative"]
            and not item.get("detectorExcluded")
            and not item.get("contentExcluded")
            else "blocked",
            "reasonCodes": ["GRID_CORRECTION_NEW_USE_EXCLUDED"]
            if item.get("newUseExcluded")
            else ["CONTENT_LEGACY_REG_EXCLUDED"]
            if item.get("contentExcluded")
            else ["GRID_CORRECTION_BUFFER"]
            if item["buffer"]
            else ["GRID_CORRECTION_EXACT_ALIAS"]
            if not item["representative"]
            else ["GRID_CORRECTION_PROTECTED_NEIGHBORHOOD"]
            if item["role"] is None
            else ["SCREEN_PARTIAL_PHOTO_EXCLUDED"]
            if item.get("detectorExcluded")
            else [],
            "splitSha256": split["sha256"],
            "expectedBoardCount": item["eligibleBoards"],
            **(
                {"weightInitialization": "from_scratch"}
                if split.get("weightInitialization") == "from_scratch"
                else {}
            ),
            **(
                {
                    "contentSamplingPolicy": split["contentSampling"]["policy"],
                    **(
                        {"evaluationContract": split["contentSampling"]["evaluationContract"]}
                        if "evaluationContract" in split["contentSampling"]
                        else {}
                    ),
                }
                if "contentSampling" in split
                else {}
            ),
            **(
                {
                    "validationPurpose": item["validationPurpose"],
                    "purposeProofSha256": item["purposeProofSha256"],
                }
                if "validationPurpose" in item
                else {}
            ),
            **(
                {"geometryOnlyTraining": True}
                if item.get("geometryOnlyTraining")
                and (
                    "contentSampling" in split
                    or split.get("weightInitialization") == "from_scratch"
                )
                else {}
            ),
            **(
                {"expectedLabelsSha256": item["qualifiedLabelsSha256"]}
                if "qualifiedLabelsSha256" in item
                else {}
            ),
            **(
                {"assessmentPolicy": "human-labeled-targets-v1"}
                if (
                    split["schemaVersion"]
                    in ("grid-correction-split-v3", "grid-correction-split-v4")
                    and (item["role"] == "REGRESSION" or item.get("validationPurpose") == "B")
                )
                else {}
            ),
        }
        for item in split["sources"]
    }
