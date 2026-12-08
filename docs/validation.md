# Validation log

This file is a chronological evidence log. Each entry retains its original scope and date.
Use [development plan](development-plan.md) for current gates and [Product Spec](product-spec.md) for current behavior.

## M0 foundation validation

Date: 2026-10-13.
Scope: The application foundation and project documents.
This report does not certify V6 visual parity.

## Environment

- Local runtime: Node.js 25.6.1 and npm 11.9.0.
- Target runtime: Node.js 24.
- Framework: Next.js 16.4.0 and React 19.3.0.
- Styles: Tailwind CSS 4.3.3.
- Motion dependency: GSAP 3.15.0.
- Browser tests: Playwright 1.64.0.

The CI configuration selects Node.js 24.
No remote CI run occurred during this task.
The lockfile records all exact versions.

## Results

| Check                       | Result  | Scope                                                          |
| --------------------------- | ------- | -------------------------------------------------------------- |
| ESLint                      | Pass    | Application code and test code                                 |
| TypeScript                  | Pass    | Strict compilation checks                                      |
| Vitest                      | Pass    | Five selection and ranking contract tests                      |
| Production build            | Pass    | Static foundation routes through webpack                       |
| Browser smoke test          | Pass    | Production route, roster, refresh, and browser errors          |
| STE document check          | Pass    | Zero findings across all project documents                     |
| Document links              | Pass    | Final document set                                             |
| Production dependency audit | Pass    | Zero reported vulnerabilities                                  |
| Full dependency audit       | Warning | Five high-severity reports in one development dependency chain |

## Build adjustment

Turbopack failed when its CSS worker tried to bind a local port.
The webpack build completed successfully.
Development and build scripts now select webpack explicitly.

## Dependency finding

The audit reports a stack-exhaustion issue in `braces`.
The ESLint dependency chain includes that package through `micromatch` and `fast-glob`.
The audit reports five affected packages in that chain.
The production-only audit reports zero affected packages.

The audit suggests a major downgrade of the Next.js lint configuration.
This task did not apply that incompatible downgrade.
Recheck the development dependency chain before M5.
Do not pass untrusted glob patterns to these development tools.

## Remaining work

M1 is now complete. M2 through M5 remain planned.
The current page shows the reference roster and snapshot date.
It does not implement the selector, history, preview, or transition controllers.
The local source database and V6 prototype remain unchanged.

## V7 prototype update

Date: 2026-10-14.
The Champion default replaces the earlier Movsar default.
The updated five unit tests and TypeScript checks pass.
The updated documents pass the STE check without findings.
The browser checks category drawers, repeated switching, refresh, and Lightweight navigation.
See [the V7 report](../outputs/designs/ufc-rankings/README-v7.md) for prototype evidence.
Application milestones M1 is now complete. M2 through M5 remain planned.

## V8 design and document alignment

Date: 2026-10-14.
V8 adds the main category heading to the drawer timeline.
The heading contains both division name and weight.
Browser samples show full departure beyond the left edge.
The settled heading transform equals none.
The last captured samples keep the same right edge after cleanup.
The browser warning and error logs are empty.
See [the V8 report](../outputs/designs/ufc-rankings/README-v8.md) and [frame samples](../outputs/designs/ufc-rankings/title-checks-v8.json).

V8 is the current accepted design reference.
Project documents now include division context, champion defaults, and all category drawers.
The production route contract uses query parameters rather than prototype hashes.
M0 remains complete.
M1 is now complete. M2 through M5 remain planned.
This document update does not add application features or repeat browser tests.

Document links pass the local path check.
The updated documents pass formatting and STE checks without findings.

## Architecture coverage clarification

Date: 2026-10-14.
The design now separates initial interface scope from complete data coverage.
All divisions use configurable production contracts.
Unranked fighters remain in the source archive.
The development plan includes additional division and unranked fighter fixtures.
The M1 report records the completed data checks. UI checks remain planned for M2 and M3.
This update changes documents only.

## Media acquisition investigation

Date: 2026-10-14.
Four athlete pages and their image candidates received bounded public HTTP checks.
The samples include another division and a fighter outside the initial rankings.
Pillow decoded 13 image responses successfully.
Four transparent WebP variants preserve aspect ratio.
Justin's tall original received a visual check.
Movsar and Justin conditional image requests returned HTTP 304.
One child sitemap supplied 26 athlete URLs.
The database contains nine duplicate normalized-name groups.
The offline extractor's six tests pass.

The V7 Lightweight full-body coverage claim was incorrect.
All 16 files with that label are 520 × 325 headshots.
The acquisition design now blocks that classification rule.
Prototype files remain unchanged.
The M1 report now records the completed production correction and media pipeline.
See [the investigation receipt](evidence/media-2026-10-14.json) for measured evidence.

## M1 completion

Date: 2026-10-14.
M1 acceptance checks passed for the complete source archive and initial media set.
Read [the delivery report](m1-report.md) and [structured receipt](evidence/m1-validation.json).
The source database and preserved prototypes remain unchanged.
M2 through M5 remain planned.

## Additional ranked media

Date: 2026-10-14.
The nine additional weight divisions contain 144 reviewed fighters.
Collection supplied 432 source images and 864 verified WebP variants.
All 18 visual batches passed identity and anatomical role checks.
The new release passes runtime contracts and production HTTP checks.
Read [ranked media expansion](ranked-media-expansion.md) for the completed report.
The source database and preserved prototypes remain unchanged.
The initial interface scope remains two divisions.

## M2 completion

Date: 2026-10-14.
M2 implements the rankings home interface with the M1 release.
All 32 ranked fighters pass click, profile, and recent result checks.
Wheel, drag, keyboard, category defaults, and selected URL refresh checks pass.
A five-entry third division fixture uses the same components.
The 14 unit tests and seven production browser tests pass.
The production build, ESLint, and TypeScript checks pass.
Desktop region geometry differs from V8 by at most one CSS pixel.
Read [the M2 report](m2-report.md) for captures and detailed scope.
M3 through M5 remain planned.

## M3 completion

Date: 2026-10-14.
M3 implements complete recorded history and persistent navigation.
Ranked and unranked opponents resolve by stable ID.
Direct entry, refresh, Back, Forward, and return selection checks pass.
Preview checks cover hover, focus, Escape, touch, and late responses.
Failure checks cover unknown IDs, empty history, failed images, and interrupted requests.
All 21 unit tests and 17 production browser tests pass.
The production build, ESLint, and TypeScript checks pass.
Read [the M3 report](m3-report.md) for screenshots and detailed evidence.
M4 and M5 remain planned.

## M4 engineering validation

Date: 2026-10-15.
M4 implements GSAP motion for selection, category changes, history, and opponent previews.
Final live glyphs retain their identity after cleanup.
Category checks cover both viewport edges and four alternating changes.
Interruption checks cover resize, return, native Back, reduced motion, and keyboard actions.
The production build, ESLint, TypeScript, and all 21 unit tests pass.
Read [the M4 report](m4-report.md) and [structured receipt](evidence/m4-validation.json) for browser results and measured frames.
Firefox browser-level Back after direct entry and reload remains a recorded compatibility difference.
A standalone page reproduces the difference; native History.back succeeds.
The user approved the mobile composition on 2026-10-15.
All 21 Chromium checks and the latest ten focused Firefox and WebKit checks pass.
Headless lab traces do not certify field INP or native 60 FPS on a release device.
M4 acceptance is complete for the agreed desktop baseline and approved mobile composition.
M5 release remains planned. Its browser and performance checks remain open.

## M5 local preparation

Date: 2026-10-15.
Node.js 24.22.0 passes the production build and all 27 unit tests.
All 21 Chromium browser tests pass on that runtime.
Two preview-target browser checks and 17 local HTTP checks pass.
Current artifact restore, repeated restore, and an isolated previous-version rebuild pass.
All 24 pipeline tests pass.
The production dependency audit reports zero advisories.
The complete audit retains five high-severity development dependency findings.
The media inventory retains 512 unknown publication rights statuses.
GitHub source CI passes after removing local interpreter and dataset dependencies from tests.
Remote build and browser checks remain skipped until the artifact URL is configured.
M5 remains in progress. No hosting release occurred.
Read [the M5 report](m5-report.md) for remaining inputs and limits.

## Division menu and ranking headshot correction

Date: 2026-10-15.
The division menu matches the V8 custom menu.
Both published rankings use reviewed 520 by 325 headshots with centered framing.
All 32 headshots pass source and variant checks.
The source database, all fighter facts, and all body image hashes remain unchanged.
The Node.js 24 production build, ESLint, TypeScript, 29 unit tests, and 25 pipeline tests pass.
All 23 Chromium checks pass, including two corrected checks on a focused rerun.
Four focused Firefox and WebKit checks pass.
The pinned archive restores successfully into an isolated root.
Read [the correction report](selector-correction.md) for test adaptations and evidence.

## All-division UI expansion

Date: 2026-10-16.
All 11 captured weight divisions are available in the UI.
All 176 fighters pass individual selection, record, profile, and recent-result checks.
Each division passes menu selection, champion default, direct history, reload, and return checks.
The source ranks retain the Women's Flyweight tie at rank six.
The desktop pages and narrow menu pass visual review.
The production build, ESLint, TypeScript, 29 unit tests, and 28 pipeline tests pass.
All 46 Chromium checks pass, including one corrected fixture on a focused rerun.
All 30 focused Firefox and WebKit checks pass.
The pinned archive restores into an isolated root.
The source database, 4581 fighter bundles, and 528 media source and variant hashes remain unchanged.
Read [the expansion report](all-divisions-report.md) for source dates, test adaptations, and evidence.
M5 remains in progress. No hosting release occurred.

## V9 prototype and documentation boundary

Date: 2026-10-23.
The local V9 prototype contains one bout, two fighter histories, formula v1.1, and historical reference bounds.
Its report records Chromium navigation, round updates, scoring fixture checks, and desktop/mobile captures.
Latest revisions restore V8 history and profile cards and remove radar click activation.
These are prototype checks, not production acceptance.
No production bout export, scoring contract, or integrated route is certified by this record.
M6 remains planned. M5 release status is unchanged.
Read [the specification and acceptance matrix](archive/bout-analysis.md) before implementation.

Documentation checks for this update:

- `npm run format:check` passes.
- Relative file links in all eight changed or added documents resolve locally.
- Application, pipeline, and browser suites were not rerun. This update changes documentation only.

## M6.1 audit and contract foundation

Date: 2026-10-23.
The read-only source audit covers 11,559 bouts and verifies an unchanged source checksum.
It records missing statistics, null control time, unsupported duration, event aliases, and historical division coverage.
Read [the contract design](m6-contract-design.md) and [audit receipt](evidence/m6-bout-audit.json).

Implemented initial bout/reference Zod schemas and a policy-independent formula v1.1 scoring function.
All 39 unit tests pass, including ten new contract and scoring checks.
Five Python duration, division, and date audit-rule tests pass.
TypeScript, ESLint, and the repository format check pass.
The current production routes, exported release, and source database remain unchanged.
The application build and browser suites were not run for these disconnected domain modules.
The complete export/media pipeline suite was not rerun; the existing pipeline is unchanged.
M6.1 remains in progress pending the cohort policy answer and artifact integration decisions.

## M6.2 export and reference generation

Date: 2026-10-23.
The user confirmed the five-year, 50-bout reference policy and 60-second short-period threshold.
M6.1 is complete. M6.2 exports all 11,559 bouts and 6,189 historical reference artifacts.
The complete extension passes runtime contracts and dataset checks.
Repeated exports produce the same version.
Isolated packaging and restoration pass after increasing the bounded archive entry limit to 40,000.
The initial 20,000-entry restore rejection and its correction are recorded in [the M6 data report](m6-data-report.md).
The active website dataset and production descriptor remain unchanged.

Node.js 24.22.0 passes the production build and type checks.
The complete pipeline suite passes 38 tests.
The unit suite includes 42 tests after the archive-bound regression was added.
Read [the structured data receipt](evidence/m6-data-validation.json) for coverage and artifact hashes.
Browser checks were not run for this stage. M6.3 and M6.4 remain pending.

## M6.3 interface and navigation

Date: 2026-10-23.
The production application integrates the V9 bout panel with the existing history and profile cards.
Node.js 24.22.0 passes the production build, TypeScript, ESLint, and 51 unit tests.
All 46 existing Chromium checks pass, including focused fixture and output-directory reruns.
The final bout suite passes ten tests per browser in Chromium, Firefox, and WebKit: 30 checks.
Desktop/mobile captures, missing-data behavior, short-sample labels, and keyboard disclosure access pass.
Read [the interface report](m6-interface-report.md) for test corrections and performance limits.
Read [the structured receipt](evidence/m6-interface-validation.json) for final counts.
M6.3 is implemented. M6.4 awaits user acceptance of the integrated preview.
The active data pointer and production release descriptor remain unchanged. M5 hosting remains pending.

## M6 transition revision

Date: 2026-10-23.
The user requested symmetric portrait and event-title motion between history and bout detail.
The final candidate passes 39 bout and motion checks across Chromium, Firefox, and WebKit.
Three existing Chromium motion checks also pass. The unit suite passes 51 tests.
The production build, TypeScript, ESLint, format check, and whitespace check pass.
The checks cover final live glyph identity, changing intermediate geometry, reverse direction, history scroll restoration, resize, and reduced motion.
An initial frame-count threshold was replaced with distinct geometry assertions. This does not certify native frame rate.
Regression checks exposed native Forward loss during server prop replay. Pinning the mounted dataset corrected that race.
The final 39-check run has no failures.
Read [the motion receipt](evidence/m6-bout-motion-validation.json).
The updated local preview uses port 3003 and `work/next-m6-motion-final`.
M6 user acceptance remains pending. The active data pointer and release descriptor are unchanged.

## M6 second UI review

Date: 2026-10-23.
The five requested revisions are implemented in `work/next-m6-review2`.
The candidate passes 45 bout and motion checks across Chromium, Firefox, and WebKit.
Three existing Chromium motion checks and 52 unit tests pass.
The production build, TypeScript, ESLint, format check, and whitespace check pass.
Checks cover matching title fonts, both badge entries, return history ownership, sticky return visibility, and separate inspection rows.
Read [the review receipt](evidence/m6-review-controls-validation.json).
The updated preview remains on port 3003. M6 user acceptance remains pending.

## M6 viewport return correction

Date: 2026-10-23.
The old preview reset document scrollY from 240 to 0 on bout return at 1169 by 670.
The fixed build retains 240 throughout sampled animation frames and after cleanup.
A subsequent native Back retains 320. Both normal and reduced-motion modes pass.
The final run passes 48 bout and motion checks across Chromium, Firefox, and WebKit.
Three existing Chromium motion checks also pass.
The production build, TypeScript, ESLint, formatting, and whitespace checks pass.
Read [the scroll receipt](evidence/m6-scroll-validation.json).
The preview remains on port 3003 and uses `work/next-m6-scroll`.
M6 acceptance remains pending. The active data pointer and release descriptor are unchanged.

## Documentation and journey audit

Date: 2026-10-24.
The documentation now includes [user journeys J01–J17](spec/user-journeys.md).
The catalog covers rankings, history, opponent previews, bout entry, participant and period changes, score inspection, return paths, direct URLs, input methods, and recovery states.
The audit compared those flows with the current components, route controller, and test descriptions.
README and AGENTS link the catalog. Requirements B25–B29 and the development plan include the recent review revisions.
Resolved cohort rules no longer appear as open product decisions.
Technical design and bout specifications distinguish implemented behavior from pending acceptance and deployment.
Documentation formatting, local links, heading anchors, and whitespace are checked for this update.
Application tests were not rerun for this documentation-only change. The prior receipts retain their original dates and scope.
M6 user acceptance and M5 release remain pending.

## Product Spec consolidation

Date: 2026-10-24.
[Product Spec](product-spec.md) is now the sole normative product logic standard.
It consolidates current behavior, 17 journeys (J01–J17), 20 critical cases (C01–C20), design, motion, scoring, module ownership, and maintenance rules.
The audit compared the spec with the current implementation and existing check receipts.
The five earlier product documents remain as superseded historical references. README, AGENTS, the documentation map, and the development plan point to the new standard.
Local-link validation passes for 226 links in 26 Markdown files, including heading anchors. Journey and critical-case identifiers are complete and unique.
Formatting and whitespace checks pass for this documentation-only update.
No application code changed in this consolidation. Application tests were not rerun; prior evidence retains its original scope and date.
M6 user acceptance and M5 release remain pending. Performance budgets are targets, not newly measured results.

## Documentation topic split and cleanup

Date: 2026-10-24.
[Product Spec](product-spec.md) is now a 44-line index for 14 owning topic documents.
J01–J17 and C01–C20 remain complete and unique.
Four superseded standards moved to `archive/`; the old duplicate journey file was removed after link migration.
The development plan decreased from 301 to 142 lines by replacing completed checklists with status and references.
The [documentation audit](documentation-audit.md) records each maintained file's disposition and separately inventories local research/prototype documents.
Historical reports now identify their dated scope. The validation heading and obsolete contributor/script entry points are corrected.
Local Markdown paths and heading anchors, formatting, and whitespace checks pass.
Application tests were not rerun for this documentation-only change. Runtime behavior, source data, preserved prototypes, and release state are unchanged.
M6 user acceptance and M5 release remain pending.

## M6 acceptance and source submission

Date: 2026-10-24.
The user accepted M6 for submission after the integrated review corrections.
Product Spec 1.2 and the development plan record that acceptance. M5 owns deployment and dataset promotion.
The submission check passes ESLint, TypeScript, 52 unit tests, and the production build through `npm run check`.
The 38-test Python pipeline suite also passes. Expected simulated collection failures are test fixtures, not failed tests.
This fresh check uses local Node.js 25.6.1 and the unchanged active dataset. Node.js 24 remains the deployment target; earlier M6 receipts record its candidate build checks.
The browser matrix was not rerun for submission. The latest viewport receipt retains its 48 three-browser bout/motion checks and three existing Chromium motion checks.
Formatting, local document links, and whitespace checks pass.
No source database, public dataset pointer, release descriptor, or preserved prototype changed. No deployment occurred.

## Accepted dataset promotion

Date: 2026-10-24.
The user requested the latest accepted dataset as the formal build version.
The existing M6 archive SHA-256 matches its recorded descriptor. Its unchanged bytes were copied into `outputs/datasets/` with a checksum sidecar and version-specific descriptor.
Node.js 24.22.0 restoration passes archive safety, complete dataset validation, and immutable installed-version comparison before switching the local pointer.
`data/release.json` now pins `2026-10-14-5949094d82ded09a` and SHA-256 `e5372188dfa6dff76358dec2754f597a87438bbf16bed64309e1bfa841184951`.
The prior archive and descriptor remain available for rollback.
The default production build passes on Node.js 24.22.0 with the promoted dataset and no preview override.
Formatting, local links, and whitespace checks pass. Browser suites were not rerun because the data bytes and runtime implementation match the accepted M6 candidate.
The snapshot date remains 2026-10-14. The source database was not changed or refreshed.
All 528 media roles still lack approved publication rights. No artifact upload, hosted deployment, or rights approval occurred.

## Deployed interaction audit

Date: 2026-10-26.
Checked the user-provided Vercel deployment through the in-app browser.
See the [audit report](performance-audit-2026-10-26.md) for journey coverage, source references, and limits.
Dial and first-navigation pending states were observed. Native bout return retained the tested document scroll position.
No FPS, INP, network trace, or full release acceptance result is claimed. Runtime code was not changed.
Only documentation formatting and whitespace checks apply to this audit change.

## Measurement specification and plan

Date: 2026-10-27.
Added the planned measurement topic and M7 implementation sequence. The Product Spec index, glossary, decision log, and roadmap link to the new scope.
No application, data, vendor configuration, or deployment changes were made. No monitoring overhead or performance improvement is claimed.
Validation for this change is limited to changed-document formatting, local document links, and whitespace. Runtime tests are not applicable to this documentation-only change.

## M7 measurement implementation

Date: 2026-10-30.
The default-off local measurement module and journey hooks are implemented. Node.js 24 production checks pass: TypeScript, 65 unit tests, and build. Lint has no errors and retains the existing unused-variable warning in `scripts/release-check.ts`.
The final measurement browser suite passes five checks. The existing bout and bout-motion suites pass 16 checks. Two warm overhead runs complete 480 measured operations in total. The first fails two numeric scene limits; the second passes all six. A separate native trace check passes, and the capture/clear heap check retains one recorder object after 50 cycles.
Bootstrap JavaScript adds 1,603 gzip bytes, below the 5KB budget. PM09 and the frozen baseline remain open because the timing runs differ and first-target timing cohorts are incomplete. No performance improvement is claimed. See the [M7 report](m7-report.md) for receipts and limits.

## Local Stats for nerds panel

Date: 2026-11-01.
The final Node.js 24 production check passes TypeScript, 68 unit tests, and build. Lint has only the existing release-check unused-variable warning. Eight capture/panel browser checks pass; final-build validation also passes 16 bout/motion checks, three panel checks, and the three-mode overhead harness. There are 24 unique functional checks across these runs.
The 120-operation warm dial comparison passes provisional median/P95 settle and frame-interval thresholds. The panel adds about 1.5–2.5ms median script time per operation against console-only capture in this sample. Initial gzip script growth is 934 bytes against that candidate. No general zero-cost or full M7 acceptance claim is made.
Formatting, changed-topic local links, and whitespace checks pass. Desktop and narrow screenshots were reviewed. See the [M7 report](m7-report.md#stats-for-nerds-extension--2026-11-01). No source data, preserved prototype, or deployment changed.

## M8 first interaction-performance pass

Date: 2026-11-02.
Preserved the before source and verified its hash/build against the checked M7 candidate. The same console recorder and external probe measured 120 warm operations per candidate. Two controlled-delay experiments measured ten trials per candidate each. Raw receipts and source archives remain in `work/m8/`; [summary](evidence/m8-comparison.json) records their hashes.
The final Node.js 24 check passes TypeScript, 71 unit tests, and production build. Lint retains only the existing unused-variable warning. All 27 selected Chromium functional tests pass; six dial/motion cases also pass in Firefox and WebKit (39 distinct browser/case combinations total). All before/after benchmark fixtures complete. Formatting, local links, and whitespace checks pass.
Controlled-delay dial feedback median changes from 282.5ms to 14.8ms. Controlled first-bout prepare median changes from 458.8ms to 318.5ms. These are mechanism experiments, not deployed latency. Warm next-fighter preparation changes from 18.2ms to 1.6ms, while most warm navigation total medians remain unchanged. See the [M8 report](m8-report.md) for all rows and limits. No GPU FPS, deployed INP, or full M7 acceptance is claimed. No data change or deployment occurred.

## Forward-entry timing review

Date: 2026-11-02.
The user requested approximately one-second rankings-to-history and history-to-bout animations. Configured duration is now 0.94 seconds for each path, plus the retained painted-frame hold, preparation, and commit. Other paths retain their schedules.
The production check passes with 71 unit tests; nine motion regressions and the timing fixture pass. Ten measured warm trials per path give total settle medians of 980.5ms and 981.9ms. This is an animation-duration revision, not a GPU FPS improvement. Read the [receipt](evidence/m8-entry-timing.json) and [M8 report](m8-report.md). No deployment occurred.

## Compact draggable diagnostics review

Date: 2026-11-02.
The user requested only the live section, smaller text, a translucent background, and free movement. The panel now retains live status, frame/long-task metrics, trend, and interpretation. Lower breakdown, environment, and action sections were removed. Console controls remain available. Close and reopen restarts a paused display.
The title bar uses pointer capture and direct coordinate writes. It reads dimensions at drag start and clamps to the viewport. Arrow keys move the focused title bar. The first production check passes 71 unit tests and retains the existing lint warning only. Final production build passes. All three panel browser checks pass, including pointer/keyboard movement, resizing a moved panel into a narrow viewport, native-menu exclusions, and close/reload cleanup. The compact desktop screenshot was reviewed. Formatting and whitespace checks pass. Earlier overhead receipts describe the expanded panel; this change does not claim a new overhead bound.

## Collector migration

Date: 2026-11-02.
Migrated the collector and upstream tests from pinned ufcdb revision `bcdea5e6ec4471be11c8e97055e76c27b2613068`. Eleven offline collector/snapshot checks and all 38 existing pipeline checks pass. Both collector CLI help commands exit successfully without collection. TypeScript and 71 application unit tests pass. Lint has only the existing release-check unused-variable warning after renaming a reserved runner variable. Document/YAML formatting and whitespace checks pass.
Normal CI now includes the offline collector suite. The manual workflow has not run on GitHub and no schedule is enabled. No user database, website pointer, deployed version, or upstream workflow changed. There was no live source collection, commit, push, or release publication. Read [migration and cutover](collector-migration.md) for remaining operational gates.

## First isolated collector update

Date: 2026-11-02.
The source baseline SHA-256 matches the production manifest. Three UFC events were collected on a copy. The first export rejected three single-sided DWCS histories; bounded source-ID-based opponent closure and an independent pairing gate were added. Fourteen collector/snapshot tests and 38 pipeline tests pass.
The corrected candidate passes integrity and identity retention checks, full website export checks, packaging, and isolated restoration. The original source hash and active website version remain unchanged. Read [collector candidate validation](collector-validation.md) and its receipt for counts, checksums, and limits. Rankings and media discovery were not refreshed; no remote workflow, snapshot publication, website deployment, or new application browser matrix ran.

## First cloud collector snapshot and website candidate

Date: 2026-11-09.
Manual run `41417007530` passed. The download checksum and independent snapshot validation match the Actions receipts. All four asset digests in the published source release match the local files. Website export, packaging, isolated restoration, ranking registry equality, and reviewed media equality passed. Read [cloud candidate validation](collector-validation.md#cloud-candidate-and-durable-snapshot) for dates, versions, and hashes. The cloud media recovery path and browser preview remain unverified. The website version and schedule did not change.

## Weekly automatic publication

Date: 2026-11-09.
[Run 42550859658](https://github.com/cyrusyin97/ufcDataBoard/actions/runs/42550859658) completed collection, media reuse on a clean runner, dataset validation, packaging, isolated restoration, 14 collector tests, 39 pipeline tests, 72 application unit tests, production build, and 10 bout browser checks. It published both releases and committed both descriptors as `543a9b9`. Vercel deployment and the deployed HTTP checks passed. The public version is `2026-11-09-6aead45623d69efa`. Its source contains 4,586 fighters, 1,281 events, 23,234 perspective rows, 11,617 bout details, and 73,612 round-stat rows. Ranking snapshots and reviewed media were reused. Lint retains the existing release-check unused-variable warning.

The parallel ordinary CI run first failed two existing browser assertions. The modified-click test used macOS Meta on Linux. It now uses ControlOrMeta. The historical fixed card-height assertion was replaced with shared-column alignment, minimum content height, and footer placement checks, while retaining the fixed reference positions and widths. Both corrected checks pass locally. Weekly publication now runs the full browser suite before publication. The first validate-only cloud run was cancelled during dependency setup after the deployment secret became available.

## Rankings preparation and parallel portrait loading

Date: 2026-11-09. Application checks passed with 72 unit tests and a production build. Seventeen loading, bout, and motion browser checks passed. The new request-order test holds the fighter response and verifies that the portrait request starts before releasing it. The generated summary is present in the server output trace.
For the local `2026-10-14-5949094d82ded09a` dataset, six runs of the original rankings assembly took 34.2–44.3ms. Reading and parsing the prepared summary took 0.60–0.65ms. Its size is 231,328 bytes. Each result was compared for exact JSON equality. These are local server-data measurements, not deployed navigation latency. Initial image priority already uses eager loading and high fetch priority. Bout-reference consolidation and intent prefetch remain future work.

## Intent preparation, embedded reference, and document synchronization

Date: 2026-11-12. The earlier statement that bout-reference consolidation and intent prefetch remain future work is superseded. Both are implemented in commit `2ba09c7`.
Checks before that commit used the local `2026-10-14-5949094d82ded09a` dataset. Formatting, lint, TypeScript, 75 unit tests, 39 pipeline tests, a production build, and three loading browser checks passed.
`npm run data:restore` then installed the pinned `2026-11-09-6aead45623d69efa` release. The archive checksum matched the descriptor. The restore reported 4,586 fighters, 23,234 records, 11,617 bouts, 11 divisions, and 528 media assets.
With this release, lint, TypeScript, 75 unit tests, formatting, and a production build passed. The Chromium browser suite passed 76 checks and skipped 7. After a clean rebuild, 13 loading and bout checks passed again.
This release has no embedded references. The embedded-reference browser check uses a fulfilled response. No dataset with embedded references has been exported or published.
The first `next build` in three sessions stopped with exit code 1 after it printed a Next.js security upgrade notice. The immediate retry passed each time. The effect on CI and Vercel builds is not measured. No dependency was changed.
Lint retains the existing release-check unused-variable warning. These are local checks. They do not certify deployed behavior.
Before the push, main had advanced to the weekly release `2026-11-10-522ad8885ede5cfe` in commit `cb2d46c`. The two local commits were rebased onto it. The restore of this release matched its checksum and reported the same counts. It also has no embedded references. Unit tests, a production build, and 13 loading and bout browser checks passed with it.

## Embedded fighter media and missing-bundle identity

Date: 2026-11-12. Local checks used the restored `2026-11-10-522ad8885ede5cfe` release. Lint, TypeScript, 77 unit tests, 40 pipeline tests, `data:check`, formatting, and a production build passed. The Chromium browser suite passed 77 checks and skipped 7.
New checks cover a 404 bundle without an index request, embedded media in one request, rejection of an embedded variant from a different version, the manifest fallback, and exported bundles that equal the media manifest. The unknown-ID browser check now expects one bundle request and no index request.
The restored release has no embedded media. The embedded-media browser check uses a fulfilled response. No dataset with embedded media has been exported or published. The production host returned 404 for a nonexistent fighter bundle on 2026-11-12.
Lint retains the existing release-check unused-variable warning. These are local checks. They do not certify deployed behavior.

## Halved division and History entry motion, dial headshots, and History warm-up

Date: 2026-12-08. Local checks used the restored `2026-12-02-2c85446eb6a0beac` release. Lint, TypeScript, 77 unit tests, formatting, and a production build passed. The Chromium browser suite passed 79 checks and skipped 7. Two new loading checks cover History warm-up without hover and mounted dial headshots. The category motion check now also verifies the default cursor on the disabled trigger.
Production measurements before the change used headless Chromium from Singapore against the `iad1` function region. The division trigger stayed disabled for approximately 0.87 s after a dial step, 0.77 s after a drag, and 1.31–1.59 s after a division change. Dial headshots that entered view took a median of approximately 370 ms and a maximum of approximately 1.0–1.2 s to load on first view. Three rows near the clip edge never loaded. The first History entry needed approximately 390 ms of preparation and 920 ms of animation, 1.36 s in total. With a warm cache, preparation took 26 ms.
Local measurements after the change used `next start` with 40 ms emulated latency and 20 Mbps download. The division trigger stayed disabled for 0.68–0.74 s after a division change. All 16 Featherweight headshots loaded before any drag. The first History entry took 136 ms of preparation and 469 ms of animation with an immediate click. After the selection settled for 1.5 s, it took 3 ms of preparation and 483 ms of animation, 530 ms in total. The first rankings screen transferred 18 media files and approximately 198 KB locally, compared with 6 files and approximately 58 KB on production before the change.
Local and production conditions differ. These values show direction and order of magnitude. They do not certify deployed behavior.
Lint retains the existing release-check unused-variable warning.
