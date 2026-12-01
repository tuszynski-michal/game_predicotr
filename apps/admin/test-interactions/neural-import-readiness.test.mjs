import assert from 'node:assert/strict';
import { after, test } from 'node:test';
import { JSDOM } from 'jsdom';
import React, { act } from 'react';
const dom = new JSDOM('<div id="root"></div>', { url: 'http://localhost' });
for (const key of [
  'window',
  'document',
  'HTMLElement',
  'Element',
  'Event',
  'MouseEvent',
  'localStorage',
])
  Object.defineProperty(globalThis, key, {
    configurable: true,
    value: dom.window[key],
  });
globalThis.IS_REACT_ACT_ENVIRONMENT = true;
const { createRoot } = await import('react-dom/client');
const { ImageFolderImportPanel } =
  await import('../src/features/imports/image-folder-import-panel.tsx');
after(() => dom.window.close());
const snapshot = {
  contractVersion: 'neural-grid-proposal-snapshot-v1',
  expectedLayoutCount: 500000,
  model: {
    profile: 'grid_profile_mumie_v1',
    modelKind: 'neural_grid',
    schemaVersion: 'grid-engine-model-manifest-v1',
    exportId: 'iteration03-f896da7196431be2',
  },
};
const progress = {
  current: 100,
  total: 100,
  failed: 0,
  succeeded: 1,
  review: 99,
  pageGeometryPreflight: {
    complete: true,
    provisionalReviewRequired: 99,
    geometryManifestChecksumSha256: 'c'.repeat(64),
  },
};
const geometry = {
  id: 'geometry',
  gameId: 'game',
  jobType: 'validate',
  status: 'completed',
  createdAt: '2026-10-06',
  inputPayload: {
    validationKind: 'page_geometry_preflight',
    preflightPolicyVersion: 'page-geometry-preflight-v13-neural-mumie-pilot',
    neuralGridProposal: snapshot,
    sourceSelectionId: 'selection',
    sourceManifestSha256: 'b'.repeat(64),
    managedSourceJobId: null,
  },
  progress,
};
const previous = {
  id: 'previous',
  gameId: 'game',
  jobType: 'import',
  status: 'completed',
  createdAt: '2026-10-06',
  startedAt: null,
  finishedAt: null,
  inputPayload: {
    importKind: 'image_directory',
    neuralGridProposal: snapshot,
    sourceSelectionId: 'selection',
    sourceManifestSha256: 'b'.repeat(64),
    pageGeometryManifest: {
      preflightJobId: 'old',
      checksumSha256: 'd'.repeat(64),
      relativePath: 'manifest.json',
    },
  },
  progress: { current: 200, total: 200, failed: 0, succeeded: 0, review: 100 },
};
const button = (text) =>
  [...document.querySelectorAll('button')].find((b) => b.textContent === text);
async function mount(prior = null, processing = false, options = {}) {
  const calls = [];
  const reportCalls = [];
  const preflightCalls = [];
  const currentGeometry = options.noGeometry
    ? null
    : processing
      ? {
          ...geometry,
          status: 'processing',
          progress: {
            ...progress,
            pageGeometryPreflight: {
              ...progress.pageGeometryPreflight,
              complete: false,
              geometryManifestChecksumSha256: null,
            },
          },
        }
      : geometry;
  const source = {
    uploadId: 'selection',
    gameId: 'game',
    manifestChecksumSha256: 'b'.repeat(64),
    displayName: 'Mumie',
    uploadedFileCount: 100,
    expectedTotalBytes: 1000,
    boardImportStatus: prior ? 'boards_imported' : 'ready',
    createdAt: '2026-10-06',
  };
  const report = options.report ?? {
    gameId: 'game',
    uploadId: 'selection',
    manifestChecksumSha256: source.manifestChecksumSha256,
    preflightChecksumSha256: 'e'.repeat(64),
    gridProfileInferenceFingerprint: 'grid',
    imageEnginePolicyRevision: 1,
    imageEnginePolicy: 'structured_lattice_v3',
    geometryEngineVariant: options.historyVariant ?? null,
    geometryEngineVariantEnabled: true,
    geometryPreflightJob: options.historyGeometry ?? currentGeometry,
    geometryPreflightArtifactReady: !processing && !options.noGeometry,
    geometryPreflightRequired: true,
    unclassifiedColdStartAllowed: true,
    symbolModelReady: false,
    sourceFileCount: 100,
    newSequenceCount: 900,
    reusedSequenceCount: 0,
    skippedSourceCount: 0,
    warnings: [],
    existingImportJob: prior,
    ...options.reportOverrides,
  };
  const unavailable = async () => ({
    error: { message: 'fixture unrelated section' },
  });
  const api = {
    listJobs: async ({ jobType }) => ({
      data:
        jobType === 'validate'
          ? options.noGeometry
            ? []
            : [options.historyGeometry ?? geometry]
          : prior
            ? [prior]
            : [],
    }),
    getJob: async () => ({ data: geometry }),
    listCuratedImageImportSources: async () => ({ data: [] }),
    listReadyBrowserImageSelections: async () =>
      options.readyResult?.() ?? { data: [source] },
    getImageImportEnginePolicy: async () => ({
      data: {
        policy: 'structured_lattice_v3',
        geometryEngineVariants: [
          { variant: 'selective_board_review_v1_1', enabled: true },
          { variant: 'structured_lattice_v4_partial_sides', enabled: true },
          { variant: 'contrast_frame_grid_v1_2', enabled: true },
        ],
      },
    }),
    getBoardImportCoverage: unavailable,
    getImageGeometryCompleteness: unavailable,
    listIncompleteGeometryImages: unavailable,
    previewReadyBrowserImageImport: async (...args) => {
      reportCalls.push(args);
      return options.previewResult?.() ?? { data: report };
    },
    startBrowserPageGeometryPreflight: async (...args) => {
      preflightCalls.push(args);
      return { data: { created: false, job: geometry } };
    },
    listBrowserPageGeometryReviewSources: async () => ({
      data: {
        sources: [],
        reviewRequiredSourceCount: 99,
        geometryManifestChecksumSha256: 'c'.repeat(64),
        managedSourceJobId: prior?.id ?? null,
      },
    }),
    startReadyBrowserImageImport: async (...args) => {
      calls.push(args);
      return (
        options.startResult ?? {
          error: { message: 'fixture stops before execution' },
        }
      );
    },
    ...options.clientOverrides,
  };
  const root = createRoot(document.getElementById('root'));
  await act(async () =>
    root.render(
      React.createElement(ImageFolderImportPanel, {
        client: api,
        apiBaseUrl: 'http://localhost',
        gameId: 'game',
        shapeGeometryConfiguration:
          options.profile === undefined
            ? 'grid_profile_mumie_v1'
            : options.profile,
      }),
    ),
  );
  if (options.openReport !== false)
    await act(async () => button('Pokaż raport').click());
  return { root, calls, reportCalls, preflightCalls, api, source };
}

for (const action of ['preflight', 'retry', 'import']) {
  test(`one folder's pending ${action} does not block queueing another folder`, async () => {
    const uploads = ['selection', 'second'];
    const folders = uploads.map((uploadId, index) => ({
      uploadId,
      gameId: 'game',
      displayName: `Folder ${uploadId}`,
      manifestChecksumSha256: index ? 'f'.repeat(64) : 'b'.repeat(64),
      uploadedFileCount: 100,
      expectedTotalBytes: 1000,
      boardImportStatus: 'ready',
      createdAt: '2026-10-06',
    }));
    const firstGeometry =
      action === 'preflight'
        ? null
        : { ...geometry, status: action === 'retry' ? 'failed' : 'completed' };
    const firstJob = {
      ...geometry,
      id: action === 'retry' ? geometry.id : 'queued-first',
      status: 'created',
    };
    const secondJob = {
      ...geometry,
      id: 'queued-second',
      status: 'created',
      inputPayload: {
        ...geometry.inputPayload,
        sourceSelectionId: 'second',
        sourceManifestSha256: folders[1].manifestChecksumSha256,
      },
    };
    const requests = [];
    let finishFirst;
    const pending = new Promise((resolve) => {
      finishFirst = resolve;
    });
    const runningImport = {
      ...previous,
      status: 'processing',
      inputPayload: { ...previous.inputPayload, sourceSelectionId: 'other' },
    };
    const jobForImport = {
      ...previous,
      status: 'created',
      id: 'queued-import',
      inputPayload: {
        ...previous.inputPayload,
        imageGeometryRollout: { geometryMode: 'structured_lattice_v3' },
      },
    };
    const { root } = await mount(runningImport, false, {
      openReport: false,
      readyResult: () => ({ data: folders }),
      clientOverrides: {
        listJobs: async ({ jobType }) => ({
          data: jobType === 'validate' ? [] : [runningImport],
        }),
        getJob: async (id) => ({
          data: id === secondJob.id ? secondJob : firstJob,
        }),
        previewReadyBrowserImageImport: async (uploadId) => ({
          data: {
            ...folders.find((folder) => folder.uploadId === uploadId),
            preflightChecksumSha256: 'e'.repeat(64),
            gridProfileInferenceFingerprint: 'grid',
            imageEnginePolicyRevision: 1,
            imageEnginePolicy: 'structured_lattice_v3',
            geometryEngineVariantEnabled: true,
            geometryPreflightJob:
              uploadId === 'selection' ? firstGeometry : null,
            geometryPreflightArtifactReady:
              uploadId === 'selection' && action === 'import',
            geometryPreflightRequired: true,
            unclassifiedColdStartAllowed: true,
            sourceFileCount: 100,
            newSequenceCount: 900,
            reusedSequenceCount: 0,
            skippedSourceCount: 0,
            warnings: [],
          },
        }),
        startBrowserPageGeometryPreflight: async (uploadId) => {
          requests.push(uploadId);
          return uploadId === 'selection'
            ? await pending
            : { data: { created: true, job: secondJob } };
        },
        retryJob: async (id) => {
          requests.push(id);
          return await pending;
        },
        startReadyBrowserImageImport: async (uploadId) => {
          requests.push(uploadId);
          return await pending;
        },
      },
    });
    const row = (uploadId) =>
      [...document.querySelectorAll('.importCompactList > li')].find((item) =>
        item.textContent.includes(`Folder ${uploadId}`),
      );
    const rowButton = (uploadId, label) =>
      [...row(uploadId).querySelectorAll('button')].find(
        (item) => item.textContent === label,
      );
    try {
      await act(async () => rowButton('selection', 'Pokaż raport').click());
      const submit = button(
        action === 'import'
          ? 'Rozpocznij pierwszy import V3 bez modelu'
          : action === 'retry'
            ? 'Ponów preflight'
            : 'Przygotuj geometrię stron',
      );
      await act(async () => submit.click());
      assert.equal(submit.disabled, true);
      await act(async () => submit.click());
      assert.equal(requests.length, 1);
      assert.equal(rowButton('selection', 'Odśwież raport').disabled, true);
      assert.equal(rowButton('second', 'Pokaż raport').disabled, false);
      await act(async () => rowButton('second', 'Pokaż raport').click());
      await act(async () =>
        rowButton('second', 'Przygotuj geometrię stron').click(),
      );
      assert.deepEqual(requests, [
        action === 'retry' ? 'geometry' : 'selection',
        'second',
      ]);
      assert.match(row('second').textContent, /queued-second/);
      await act(async () =>
        finishFirst(
          action === 'retry'
            ? { data: firstJob }
            : {
                data: {
                  created: true,
                  job: action === 'import' ? jobForImport : firstJob,
                },
              },
        ),
      );
      assert.ok(rowButton('second', 'Odśwież preflight geometrii'));
      assert.equal(
        row('selection')
          .querySelector('[role="status"]')
          .textContent.includes(
            action === 'import' ? jobForImport.id : firstJob.id,
          ),
        true,
      );
      assert.match(
        row('second').querySelector('[role="status"]').textContent,
        /queued-second/,
      );
    } finally {
      await act(async () => root.unmount());
    }
  });
}

test('unbound warning opens only the affected photo and restores the full preview explicitly or after reopening', async () => {
  for (const reason of [
    'NEURAL_GRID_SLOT_BINDING_REQUIRED',
    'NEURAL_GRID_SOURCE_TIME_LIMIT',
  ]) {
    localStorage.clear();
    const sources = [
      'seq_1-9.jpg',
      'seq_10657-10665.jpg',
      'seq_10-18.jpg',
      'saved.jpg',
    ].map((name, index) => ({
      sourceRelativePath: name,
      sourceChecksumSha256: String(index).repeat(64),
      expectedBoardCount: 9,
      reviewReason: 'review_required',
      rejectionReasonCode: index === 1 || index === 3 ? reason : null,
      savedSincePreflight: index === 3,
      neuralProposalBinding: null,
      neuralProposal: {
        sourceWidth: 600,
        sourceHeight: 400,
        detections: [],
        originalRange: { sequenceRangeStart: 1, sequenceRangeEnd: 9 },
        engineSnapshot: snapshot,
      },
    }));
    const { root, calls, preflightCalls } = await mount(null, false, {
      reportOverrides: {
        neuralUnboundSourceCount: 1,
        neuralUnboundAttestedBoardCount: 9,
        neuralUnboundCountPreflightJobId: geometry.id,
      },
      clientOverrides: {
        listBrowserPageGeometryReviewSources: async () => ({
          data: {
            sources,
            geometryManifestChecksumSha256: 'c'.repeat(64),
          },
        }),
      },
    });
    try {
      await act(async () => button('Przypisz plansze ręcznie').click());
      const filtered = document.querySelector(
        '[aria-label="Propozycje sieci zdjęcia"]',
      );
      assert.match(filtered.textContent, /Zdjęcie 1\/1/);
      assert.match(filtered.textContent, /seq_10657-10665\.jpg/);
      assert.doesNotMatch(
        filtered.textContent,
        /seq_1-9\.jpg|seq_10-18\.jpg|saved\.jpg/,
      );
      assert.equal(button('Następne zdjęcie').disabled, true);
      assert.match(document.body.textContent, /propozycje sieci dla zdjęć 99/);
      assert.match(
        document.body.textContent,
        /Zdjęcia bez przypisania plansz \(1\)/,
      );
      await act(async () => button('Pokaż wszystkie propozycje sieci').click());
      assert.match(
        document.querySelector('[aria-label="Propozycje sieci zdjęcia"]')
          .textContent,
        /Zdjęcie 1\/3.*seq_1-9\.jpg/,
      );
      await act(async () => button('Przypisz plansze ręcznie').click());
      assert.match(
        document.querySelector('[aria-label="Propozycje sieci zdjęcia"]')
          .textContent,
        /Zdjęcie 1\/1.*seq_10657-10665\.jpg/,
      );
      const details = document
        .querySelector('[aria-label="Propozycje sieci zdjęcia"]')
        .closest('details');
      await act(async () => {
        details.open = false;
        details.dispatchEvent(new Event('toggle'));
      });
      await act(async () => {
        details.open = true;
        details.dispatchEvent(new Event('toggle'));
      });
      assert.match(
        document.querySelector('[aria-label="Propozycje sieci zdjęcia"]')
          .textContent,
        /Zdjęcie 1\/3/,
      );
      assert.deepEqual(calls, []);
      assert.deepEqual(preflightCalls, []);
    } finally {
      await act(async () => root.unmount());
    }
  }
});

test('existing Import button is enabled for a completed 99-review neural report and sends pinned manifest only on explicit click', async () => {
  const { root, calls, reportCalls } = await mount();
  try {
    const start = button('Rozpocznij pierwszy import V3 bez modelu');
    assert.ok(start);
    assert.equal(start.disabled, false);
    assert.equal(calls.length, 0);
    await act(async () => start.click());
    assert.equal(calls.length, 1);
    assert.equal(calls[0][1].geometryPreflightJobId, geometry.id);
    assert.equal(calls[0][1].geometryManifestChecksumSha256, 'c'.repeat(64));
    assert.equal(Object.hasOwn(calls[0][1], 'geometryEngineVariant'), false);
    assert.equal(
      Object.hasOwn(reportCalls[0][1], 'geometryEngineVariant'),
      false,
    );
  } finally {
    await act(async () => root.unmount());
  }
});

test('restored all-review neural report shows proposals and actual analysis without dispatching import', async () => {
  const allReview = {
    ...geometry,
    progress: {
      ...progress,
      succeeded: 0,
      review: 100,
      pageGeometryPreflight: {
        ...progress.pageGeometryPreflight,
        provisionalReviewRequired: 100,
      },
    },
  };
  for (let attempt = 0; attempt < 2; attempt++) {
    let reviewRequests = 0;
    const { root, calls, preflightCalls } = await mount(null, false, {
      historyGeometry: allReview,
      clientOverrides: {
        listBrowserPageGeometryReviewSources: async () => {
          reviewRequests++;
          return {
            data: {
              sources: Array.from({ length: 100 }, (_, index) => ({
                reviewReason: 'review_required',
                savedSincePreflight: false,
                sourceRelativePath: `seq_${index * 9 + 1}-${index * 9 + 9}.jpg`,
                sourceChecksumSha256: index.toString(16).padStart(64, '0'),
                expectedBoardCount: 9,
                neuralProposalBinding: null,
                neuralProposal: {
                  contractVersion: 'neural-grid-proposal-v1',
                  gameId: 'game',
                  sourceSelectionId: 'selection',
                  sourceChecksumSha256: index.toString(16).padStart(64, '0'),
                  proposalChecksumSha256: 'f'.repeat(64),
                  sourceWidth: 600,
                  sourceHeight: 400,
                  originalRange: {
                    sequenceRangeStart: index * 9 + 1,
                    sequenceRangeEnd: index * 9 + 9,
                  },
                  engineSnapshot: snapshot,
                  detections: [],
                },
              })),
              reviewRequiredSourceCount: 100,
              geometryManifestChecksumSha256: 'c'.repeat(64),
            },
          };
        },
      },
    });
    try {
      assert.equal(
        reviewRequests,
        0,
        'closed preview must not load all neural sources',
      );
      assert.equal(
        document.querySelector('[aria-label="Propozycje sieci zdjęcia"]'),
        null,
      );
      const details = [...document.querySelectorAll('details')].find(
        (element) =>
          element
            .querySelector('summary')
            ?.textContent.includes('Podgląd propozycji sieci'),
      );
      assert.ok(details);
      await act(async () => {
        details.open = true;
        details.dispatchEvent(new Event('toggle'));
      });
      assert.equal(reviewRequests, 1);
      const text = document.body.textContent;
      assert.match(text, /Podgląd propozycji sieci i numeracji zdjęć \(100\)/);
      assert.match(
        text,
        /Licznik obejmuje propozycje sieci, a nie liczbę błędnych zdjęć/,
      );
      assert.match(text, /Przeanalizowane zdjęcia100\/100/);
      assert.match(text, /Model siatki — wersjaiteration03-f896da7196431be2/);
      assert.doesNotMatch(
        text,
        /Ręczna korekta zdjęć geometrii|odroczone zdjęcia|zarejestrowane zdjęcia 0|Pokrycie geometrii źródeł|Oddzielna pula niepełnych siatek|Wzorzec wymaga/,
      );
      assert.equal(
        button('Rozpocznij pierwszy import V3 bez modelu').disabled,
        false,
      );
      assert.deepEqual(calls, []);
      assert.deepEqual(preflightCalls, []);
    } finally {
      await act(async () => root.unmount());
    }
  }
});

test('import does not mount or request grid diagnostics', async () => {
  const requests = [];
  const { root } = await mount(null, false, {
    clientOverrides: {
      getImageGeometryCompleteness: async () => {
        requests.push('report');
        return { error: {} };
      },
      listIncompleteGeometryImages: async () => {
        requests.push('images');
        return { error: {} };
      },
    },
  });
  try {
    assert.deepEqual(requests, []);
    assert.doesNotMatch(
      document.body.textContent,
      /Kompletność siatek zdjęć|Diagnostyka siatek zdjęć/,
    );
  } finally {
    await act(async () => root.unmount());
  }
});

test('a successful Mumie import reports V3 rather than the undefined classical fallback', async () => {
  const job = {
    ...previous,
    id: 'new-neural-import',
    status: 'created',
    inputPayload: {
      ...previous.inputPayload,
      imageGeometryRollout: { geometryMode: 'structured_lattice_v3' },
    },
  };
  const { root, calls } = await mount(null, false, {
    startResult: { data: { created: true, job } },
  });
  try {
    await act(async () =>
      button('Rozpocznij pierwszy import V3 bez modelu').click(),
    );
    assert.equal(calls.length, 1);
    assert.match(
      document.body.textContent,
      /Import new-neural-import utworzony w V3/,
    );
    assert.doesNotMatch(document.body.textContent, /utworzony w v1.0/);
  } finally {
    await act(async () => root.unmount());
  }
});

test('fresh Mumie mounts show selected V3, hide classical choices and do not start processing', async () => {
  for (let restart = 0; restart < 2; restart++) {
    const { root, calls, reportCalls, preflightCalls } = await mount(
      null,
      false,
      { openReport: false },
    );
    try {
      const radios = [
        ...document.querySelectorAll('input[name="geometry-engine-variant"]'),
      ];
      assert.equal(radios.length, 1);
      assert.equal(radios[0].checked, true);
      assert.match(
        radios[0].closest('label').textContent,
        /V3 — sieć neuronowa/,
      );
      assert.equal(button('Przetwórz w v1.1'), undefined);
      assert.equal(document.querySelector('select'), null);
      assert.match(document.body.textContent, /przeznaczone do usunięcia/);
      assert.equal(reportCalls.length, 0);
      assert.equal(preflightCalls.length, 0);
      assert.equal(calls.length, 0);
    } finally {
      await act(async () => root.unmount());
    }
  }
});

test('777 v2 profile mounts select V3 with its own label and hide V1.1', async () => {
  const { root, calls, reportCalls, preflightCalls } = await mount(
    null,
    false,
    { openReport: false, profile: 'grid_profile_777_v2' },
  );
  try {
    const radios = [
      ...document.querySelectorAll('input[name="geometry-engine-variant"]'),
    ];
    assert.equal(radios.length, 1);
    assert.equal(radios[0].checked, true);
    assert.match(
      radios[0].closest('label').textContent,
      /V3 — sieć neuronowa \(777 v2\)/,
    );
    assert.equal(button('Przetwórz w v1.1'), undefined);
    assert.equal(document.querySelector('select'), null);
    assert.equal(reportCalls.length, 0);
    assert.equal(preflightCalls.length, 0);
    assert.equal(calls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
});

test('Mumie explicit geometry preparation omits the classical variant', async () => {
  const { root, calls, preflightCalls } = await mount(null, false, {
    noGeometry: true,
  });
  try {
    assert.doesNotMatch(
      document.body.textContent,
      /Wariant dopasowania zdjęcia/,
    );
    assert.match(document.body.textContent, /Źródło geometrii neuronowej/);
    const reportVersion = [...document.querySelectorAll('dt')].find(
      (element) => element.textContent === 'Wersja silnika siatki',
    );
    assert.match(
      reportVersion.nextElementSibling.textContent,
      /V3 — sieć neuronowa/,
    );
    await act(async () => button('Przygotuj geometrię stron').click());
    assert.equal(preflightCalls.length, 1);
    assert.equal(
      Object.hasOwn(preflightCalls[0][1], 'geometryEngineVariant'),
      false,
    );
    assert.equal(calls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
});

test('777 keeps V1.1, classical registration and its selected request value', async () => {
  const { root, reportCalls, preflightCalls } = await mount(null, false, {
    openReport: false,
    profile: 'framed_full_page_v2',
    noGeometry: true,
  });
  try {
    const radios = [
      ...document.querySelectorAll('input[name="geometry-engine-variant"]'),
    ];
    assert.equal(radios.length, 1);
    assert.equal(radios[0].checked, true);
    assert.equal(radios[0].disabled, false);
    assert.match(radios[0].closest('label').textContent, /v1.1/);
    assert.doesNotMatch(document.body.textContent, /V3 — sieć neuronowa/);
    assert.equal(button('Przetwórz w v1.1').disabled, false);
    await act(async () => button('Pokaż raport').click());
    assert.equal(
      reportCalls[0][1].geometryEngineVariant,
      'selective_board_review_v1_1',
    );
    const registration = document.querySelector('select');
    assert.ok(registration);
    await act(async () => {
      registration.value = 'board_area_test';
      registration.dispatchEvent(new Event('change', { bubbles: true }));
    });
    await act(async () => button('Przygotuj geometrię stron').click());
    assert.equal(
      preflightCalls[0][1].pageRegistrationVariant,
      'board_area_test',
    );
  } finally {
    await act(async () => root.unmount());
  }
});

test('opening a pinned classical V1.2 report preserves its version while the deprecated picker stays hidden', async () => {
  const historyGeometry = {
    ...geometry,
    inputPayload: {
      validationKind: 'page_geometry_preflight',
      sourceSelectionId: 'selection',
      sourceManifestSha256: 'b'.repeat(64),
      contrastFrameGridV12Profile: { profileVersion: 'historical-fixture' },
    },
  };
  const { root, reportCalls, calls } = await mount(null, false, {
    profile: 'framed_full_page_v2',
    historyVariant: 'contrast_frame_grid_v1_2',
    historyGeometry,
  });
  try {
    assert.equal(
      reportCalls[0][1].geometryEngineVariant,
      'contrast_frame_grid_v1_2',
    );
    assert.match(document.body.textContent, /Wariant dopasowania zdjęcia/);
    assert.match(
      document.body.textContent,
      /Otwarty raport historyczny używa v1.2/,
    );
    const radios = [
      ...document.querySelectorAll('input[name="geometry-engine-variant"]'),
    ];
    assert.equal(radios.length, 1);
    assert.match(radios[0].closest('label').textContent, /v1.1/);
    assert.equal(calls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
});

test('after restart pending-only neural history keeps source correction/report accessible and enables changed manifest import', async () => {
  const { root, calls } = await mount(JSON.parse(JSON.stringify(previous)));
  try {
    assert.ok(button('Odśwież raport'));
    assert.equal(
      button('Rozpocznij pierwszy import V3 bez modelu').disabled,
      false,
    );
    assert.match(document.body.textContent, /Źródła oczekujące na przypisanie/);
    assert.equal(calls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
});

test('polling a processing frozen neural preflight unlocks Import when its 99-review manifest completes', async () => {
  const { root, calls } = await mount(null, true);
  try {
    await act(async () => {});
    assert.equal(
      button('Rozpocznij pierwszy import V3 bez modelu').disabled,
      false,
    );
    assert.equal(calls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
});

test('folder list failure is visible and refresh recovers the actionable folder after remount', async () => {
  let failed = true;
  const options = {
    openReport: false,
    noGeometry: true,
    readyResult: () =>
      failed
        ? { error: { code: 'LIST_FAILURE', message: 'temporary list failure' } }
        : undefined,
  };
  let { root, calls, preflightCalls } = await mount(null, false, options);
  try {
    assert.match(
      document.body.textContent,
      /Nie udało się wczytać przesłanych folderów/,
    );
    assert.match(document.body.textContent, /temporary list failure/);
    assert.equal(button('Pokaż raport'), undefined);
    failed = false;
    await act(async () => button('Odśwież status').click());
    assert.doesNotMatch(document.body.textContent, /temporary list failure/);
    assert.ok(button('Pokaż raport'));
    assert.equal(calls.length, 0);
    assert.equal(preflightCalls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
  ({ root, calls, preflightCalls } = await mount(null, false, options));
  try {
    assert.ok(button('Pokaż raport'));
    assert.equal(calls.length, 0);
    assert.equal(preflightCalls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
});

test('failed folder-list refresh preserves a previously loaded card', async () => {
  let failed = false;
  const { root } = await mount(null, false, {
    openReport: false,
    noGeometry: true,
    readyResult: () =>
      failed
        ? { error: { code: 'LIST_FAILURE', message: 'list offline' } }
        : undefined,
  });
  try {
    assert.ok(button('Pokaż raport'));
    failed = true;
    await act(async () => button('Odśwież status').click());
    assert.ok(button('Pokaż raport'));
    assert.match(document.body.textContent, /list offline/);
  } finally {
    await act(async () => root.unmount());
  }
});

test('empty and loading folder states are explicit', async () => {
  let resolveList;
  const pending = new Promise((resolve) => {
    resolveList = resolve;
  });
  const { root } = await mount(null, false, {
    openReport: false,
    noGeometry: true,
    clientOverrides: { listReadyBrowserImageSelections: () => pending },
  });
  try {
    assert.match(document.body.textContent, /Wczytywanie przesłanych folderów/);
    await act(async () => resolveList({ data: [] }));
    assert.doesNotMatch(
      document.body.textContent,
      /Wczytywanie przesłanych folderów/,
    );
    assert.match(
      document.body.textContent,
      /Brak przesłanych folderów dla tej gry/,
    );
  } finally {
    await act(async () => root.unmount());
  }
});

test('late older folder list cannot remove a folder recovered by refresh', async () => {
  let resolveOldList;
  const oldList = new Promise((resolve) => {
    resolveOldList = resolve;
  });
  let listCalls = 0;
  let storedSource;
  const { root, source } = await mount(null, false, {
    openReport: false,
    noGeometry: true,
    clientOverrides: {
      listReadyBrowserImageSelections: () =>
        ++listCalls === 1 ? oldList : Promise.resolve({ data: [storedSource] }),
    },
  });
  storedSource = source;
  try {
    await act(async () => button('Odśwież status').click());
    assert.ok(button('Pokaż raport'));
    await act(async () => resolveOldList({ data: [] }));
    assert.ok(button('Pokaż raport'));
    assert.doesNotMatch(document.body.textContent, /Brak przesłanych folderów/);
  } finally {
    await act(async () => root.unmount());
  }
});

test('finalized upload stays visible and retryable when its report fails', async () => {
  let finalized = false;
  let reportFailed = true;
  let storedSource;
  const file = new File(['jpeg'], 'seq_1-9.jpg', { type: 'image/jpeg' });
  Object.defineProperty(file, 'webkitRelativePath', {
    value: 'Mumie/seq_1-9.jpg',
  });
  const { root, source, calls, preflightCalls } = await mount(null, false, {
    openReport: false,
    noGeometry: true,
    readyResult: () => ({ data: finalized ? [storedSource] : [] }),
    previewResult: () =>
      reportFailed
        ? {
            error: {
              code: 'REPORT_FAILURE',
              message: 'report temporarily unavailable',
            },
          }
        : undefined,
    clientOverrides: {
      planBrowserImageSelectionUpload: async () => ({
        data: {
          filesToUpload: [{ sourceIndex: 0, uploadIndex: 0 }],
          uploadFileCount: 1,
          selectedFileCount: 1,
          skippedCompleteSourceCount: 0,
          skippedCanonicalRanges: [],
          skippedCompleteSources: [],
          planChecksumSha256: 'a'.repeat(64),
        },
      }),
      createBrowserImageSelection: async () => ({
        data: { uploadId: 'selection' },
      }),
      uploadBrowserImageSelectionFile: async () => ({ data: {} }),
      finalizeBrowserImageSelection: async () => {
        finalized = true;
        return { data: { status: 'selected', supportedFileCount: 1 } };
      },
      cancelBrowserImageSelection: async () => {
        assert.fail('finalized upload must remain');
      },
    },
  });
  storedSource = source;
  try {
    const input = document.querySelector('input[type="file"]');
    Object.defineProperty(input, 'files', {
      configurable: true,
      value: [file],
    });
    await act(async () =>
      input.dispatchEvent(new Event('change', { bubbles: true })),
    );
    assert.equal(finalized, true);
    assert.ok(button('Odśwież raport'));
    assert.match(document.body.textContent, /report temporarily unavailable/);
    reportFailed = false;
    await act(async () => button('Odśwież raport').click());
    assert.doesNotMatch(
      document.body.textContent,
      /report temporarily unavailable/,
    );
    assert.ok(button('Przygotuj geometrię stron'));
    assert.equal(calls.length, 0);
    assert.equal(preflightCalls.length, 0);
  } finally {
    await act(async () => root.unmount());
  }
});

test('TASK-1004 neutral and both legacy V3 configurations route new selections through V3', async () => {
  for (const profile of [
    'neural_grid_v3',
    'grid_profile_mumie_v1',
    'grid_profile_777_v2',
  ]) {
    const { root, reportCalls } = await mount(null, false, {
      profile,
      noGeometry: true,
    });
    try {
      const toolbar = document.querySelector('.importEngineChoice');
      assert.match(toolbar.textContent, /V3 — sieć neuronowa/);
      assert.equal(toolbar.querySelectorAll('label').length, 1);
      assert.equal(reportCalls.at(-1)[2], undefined);
    } finally {
      await act(async () => root.unmount());
    }
  }
});

test('TASK-1004 switching a classical selection to neutral V3 drops the old radio and request variant', async () => {
  const { root, api, reportCalls } = await mount(null, false, {
    profile: 'framed_full_page_v2',
    noGeometry: true,
    openReport: false,
  });
  try {
    assert.match(
      document.querySelector('.importEngineChoice label').textContent,
      /v1.1/,
    );
    await act(async () =>
      root.render(
        React.createElement(ImageFolderImportPanel, {
          client: api,
          apiBaseUrl: 'http://localhost',
          gameId: 'game',
          gameCode: 'new-game',
          shapeGeometryConfiguration: 'neural_grid_v3',
        }),
      ),
    );
    assert.match(
      document.querySelector('.importEngineChoice label').textContent,
      /V3 — sieć neuronowa/,
    );
    await act(async () => button('Pokaż raport').click());
    assert.equal(reportCalls.at(-1)[2], undefined);
    await act(async () =>
      root.render(
        React.createElement(ImageFolderImportPanel, {
          client: api,
          apiBaseUrl: 'http://localhost',
          gameId: 'legacy',
          gameCode: '7',
          shapeGeometryConfiguration: 'framed_full_page_v2',
        }),
      ),
    );
    assert.match(
      document.querySelector('.importEngineChoice label').textContent,
      /v1.1/,
    );
  } finally {
    await act(async () => root.unmount());
  }
});
