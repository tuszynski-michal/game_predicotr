"""Purpose refinement of existing photo roles; no alternative source registry."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import PureWindowsPath
from typing import Any

from .grid_correction_split import BUFFER_PHOTOS, CorrectionSplitSource, _prepare
from .grid_training_cohorts import GridCohortError, digest

PURPOSE_POLICY = "application-grid-corrections-v4"
PURPOSE_SNAPSHOT = "application-grid-snapshot-v4"
PURPOSE_SPLIT = "grid-correction-split-v4"
ASSESSMENT_POLICY = "human-labeled-targets-v1"


def require_source_purpose(source: CorrectionSplitSource, choice: str) -> None:
    if (
        source.frozen_role not in (None, "VALIDATION")
        or source.frozen_buffer
        or (choice == "BUFFER" and source.frozen_role is not None)
        or (choice != "BUFFER" and "VALIDATION" not in source.allowed_roles)
    ):
        raise GridCohortError("GRID_VALIDATION_PURPOSE_CONFLICT", "An existing role is protected.")


def require_purpose_protection(context: dict[str, Any], purpose: str) -> None:
    """The same existing-purpose/exposure guard for refinement and presentation."""
    prior = set(context.get("validationPurposes", []))
    if len(prior) > 1 or (prior and prior != {purpose}):
        raise GridCohortError("GRID_VALIDATION_PURPOSE_CONFLICT", "Prior purpose is protected.")
    if purpose in {"B", "BUFFER"} and context.get("selectionExposed"):
        raise GridCohortError("GRID_VALIDATION_SELECTION_EXPOSED", "Legacy selection is A-only.")
    if purpose == "B" and context.get("diagnosticExposed"):
        raise GridCohortError(
            "GRID_VALIDATION_DIAGNOSTIC_EXPOSED", "Diagnostic controls are excluded."
        )


def validation_component_choices(
    sources: list[CorrectionSplitSource], contexts: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    """Project the solver's exact closure; never infer grouping or persist choices.

    Allowed means the existing role/purpose/exposure guards allow the choice, not
    that a resulting whole split meets its unchanged minima or buffer constraints.
    """
    _, components, _, _, _, _ = _prepare(tuple(sources))
    groups: dict[str, list[CorrectionSplitSource]] = defaultdict(list)
    for source in sources:
        groups[components.find(source.source_id)].append(source)
    result = []
    for members in sorted(groups.values(), key=lambda items: min(x.source_id for x in items)):
        members = sorted(members, key=lambda item: item.source_id)
        options = []
        for purpose in ("A", "B", "BUFFER"):
            try:
                for member in members:
                    require_source_purpose(member, purpose)
                    require_purpose_protection(contexts[member.source_id], purpose)
            except GridCohortError as error:
                options.append({"purpose": purpose, "allowed": False, "reasonCodes": [error.code]})
            else:
                options.append({"purpose": purpose, "allowed": True, "reasonCodes": []})
        prior = sorted(
            {
                value
                for item in members
                for value in contexts[item.source_id].get("validationPurposes", [])
            }
        )
        result.append(
            {
                "componentKey": digest([item.source_id for item in members]),
                "sources": [
                    {
                        "sourceId": item.source_id,
                        "displayName": PureWindowsPath(item.logical_filename).name,
                        "rangeStart": item.attested_start,
                        "rangeEnd": item.attested_end,
                        "qualifiedBoards": item.eligible_boards,
                    }
                    for item in members
                ],
                "priorRoles": sorted(
                    {
                        role
                        for item in members
                        for role in contexts[item.source_id].get("priorRoles", [])
                    }
                ),
                "priorPurposes": prior,
                "options": options,
            }
        )
    return result


def constrain_validation_sources(
    sources: list[CorrectionSplitSource],
    assignments: dict[str, str],
) -> list[CorrectionSplitSource]:
    """Pin explicit components in the existing solver, without optimizing A/B."""
    _, components, _, _, _, _ = _prepare(tuple(sources))
    requested: dict[str, str] = {}
    ids = {source.source_id for source in sources}
    if not assignments.keys() <= ids:
        raise GridCohortError("GRID_VALIDATION_ASSIGNMENT_INVALID", "Unknown source.")
    for key, purpose in assignments.items():
        component = components.find(key)
        if purpose not in {"A", "B", "BUFFER"} or requested.get(component, purpose) != purpose:
            raise GridCohortError(
                "GRID_VALIDATION_COMPONENT_CONFLICT", "A component has one purpose."
            )
        requested[component] = purpose
    result = []
    for source in sources:
        choice = requested.get(components.find(source.source_id))
        if choice is None:
            result.append(source)
            continue
        require_source_purpose(source, choice)
        result.append(
            replace(
                source,
                frozen_role=None if choice == "BUFFER" else "VALIDATION",
                frozen_buffer=choice == "BUFFER",
            )
        )
    return result


def refine_validation_purposes(
    split: dict[str, Any],
    sources: list[CorrectionSplitSource],
    contexts: dict[str, dict[str, Any]],
    assignments: dict[str, str],
    *,
    full_training: bool,
    buffer_photos: int = BUFFER_PHOTOS,
) -> dict[str, Any]:
    """Explicit whole-component refinement, preserving all population and buffers.

    Omitted fresh validation components are A. An explicit BUFFER consumes a whole
    unprotected component; it never releases an existing role. No writes occur here.
    """
    copies, components, orders, _, _, _ = _prepare(tuple(sources))
    source_ids = {source.source_id for source in sources}
    if not assignments.keys() <= source_ids or set(assignments.values()) - {"A", "B", "BUFFER"}:
        raise GridCohortError("GRID_VALIDATION_ASSIGNMENT_INVALID", "Unknown source or purpose.")
    requested: dict[str, set[str]] = defaultdict(set)
    for source_id, purpose in assignments.items():
        requested[components.find(source_id)].add(purpose)
    if any(len(values) != 1 for values in requested.values()):
        raise GridCohortError("GRID_VALIDATION_COMPONENT_CONFLICT", "A component has one purpose.")
    pins = [dict(item) for item in split["sources"]]
    effective: dict[str, str | None] = {}
    counts: dict[str, Counter[str]] = defaultdict(Counter)
    for pin in pins:
        key = pin["sourceId"]
        context = contexts[key]
        choice = requested.get(components.find(key))
        role = pin["role"]
        prior = set(context.get("validationPurposes", []))
        if choice and role != "VALIDATION" and not (choice == {"BUFFER"} and role is None):
            raise GridCohortError(
                "GRID_VALIDATION_ASSIGNMENT_INVALID", "Only validation components can be refined."
            )
        purpose = next(iter(choice)) if choice else (next(iter(prior)) if len(prior) == 1 else "A")
        if role == "VALIDATION":
            require_purpose_protection(context, purpose)
            if purpose == "BUFFER":
                pin.update(role=None, buffer=True, validationPurpose=None, eligibleBoards=0)
                role = None
            else:
                pin["validationPurpose"] = purpose
                count = pin.get("qualifiedBoards", pin["eligibleBoards"])
                excluded = full_training and purpose == "A" and count != 9
                pin.update(eligibleBoards=0 if excluded else count, detectorExcluded=excluded)
        else:
            pin["validationPurpose"] = None
        if (
            role == "REGRESSION"
            and context.get("diagnosticExposed")
            and not pin.get("contentExcluded")
        ):
            raise GridCohortError(
                "GRID_VALIDATION_DIAGNOSTIC_EXPOSED", "Diagnostic regression is excluded."
            )
        pin["purposeProofSha256"] = context["proofSha256"]
        effective[key] = f"VALIDATION-{purpose}" if role == "VALIDATION" else role
        if pin["representative"] and role and pin["eligibleBoards"]:
            label = effective[key]
            assert label is not None
            counts[label]["photos"] += 1
            counts[label]["boards"] += pin["eligibleBoards"]
            counts[label]["fullPhotos"] += int(pin["eligibleBoards"] == 9)
    # Known order counts unique photos, including unlabelled buffers. Unknown
    # imports were already unioned into an indivisible component by _prepare.
    by_photo: dict[str, str | None] = {}
    for source in sources:
        photo = copies.find(source.source_id)
        value = effective[source.source_id]
        if photo in by_photo and by_photo[photo] != value:
            raise GridCohortError("GRID_VALIDATION_COMPONENT_CONFLICT", "Copies differ in purpose.")
        by_photo[photo] = value
    for order in orders:
        previous: tuple[int, str] | None = None
        for index, photo in enumerate(order.photo_keys):
            role = by_photo[photo]
            if role is None:
                continue
            if previous and role != previous[1] and index - previous[0] - 1 < buffer_photos:
                raise GridCohortError(
                    "GRID_VALIDATION_BUFFER_REQUIRED", "Ten unique photos separate roles."
                )
            previous = index, role
    # A source excluded from new use keeps its historical role and purpose as a
    # neighborhood anchor; legacy VALIDATION without a purpose served as A.
    anchors: dict[str, set[str]] = defaultdict(set)
    for source in sources:
        if not source.new_use_excluded:
            continue
        context = contexts[source.source_id]
        purposes = set(context.get("validationPurposes", [])) & {"A", "B"} or {"A"}
        for prior_role in set(context.get("priorRoles", [])) - {"BUFFER"}:
            anchors[copies.find(source.source_id)].update(
                {f"VALIDATION-{value}" for value in purposes}
                if prior_role == "VALIDATION"
                else {prior_role}
            )
    for order in orders:
        for index, photo in enumerate(order.photo_keys):
            for label in anchors.get(photo, ()):
                for neighbor in order.photo_keys[
                    max(0, index - BUFFER_PHOTOS) : index + BUFFER_PHOTOS + 1
                ]:
                    if by_photo[neighbor] not in (None, label):
                        raise GridCohortError(
                            "GRID_VALIDATION_BUFFER_REQUIRED",
                            "Ten unique photos separate a new role from an excluded anchor.",
                        )
    for role, photos, boards in (("TRAIN", 10, 30), ("VALIDATION-A", 5, 15), ("REGRESSION", 5, 15)):
        if counts[role]["photos"] < photos or counts[role]["boards"] < boards:
            raise GridCohortError(
                "GRID_COHORT_MINIMUM_NOT_MET", f"Existing minima are unmet for {role}."
            )
    result = {key: value for key, value in split.items() if key != "sha256"}
    result.update(
        schemaVersion=PURPOSE_SPLIT,
        solverVersion="explicit-validation-components-v1",
        sources=pins,
        validationAssignments=dict(sorted(assignments.items())),
        purposeCounts={key: dict(value) for key, value in sorted(counts.items())},
    )
    return {**result, "sha256": digest(result)}
