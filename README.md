# MathBridge AI 2.0 — THCS trial release

A bilingual Vietnamese/English static mathematics learning application for Grades 6–9, rebuilt from Mỹ Linh's December 2026 project plan. See [HUONG_DAN.md](HUONG_DAN.md) for the Vietnamese beginner setup and GitHub Pages guide; see [DOI_CHIEU_YEU_CAU.md](DOI_CHIEU_YEU_CAU.md) for scope and limitations.

## Run locally

Install Node.js LTS (20 or newer supported), then run in this directory:

```sh
npm start
```

Open http://localhost:4173. On Windows PowerShell, use `npm.cmd start` if script execution is blocked. No dependency installation or build step is required. Do not open index.html using a file:// URL because the application fetches JSON data.

## Delivered scope

- Eight modules: Learn, Lab, Practice, Challenge/Proof, Teacher, AI, Journey and Connect.
- 61 planned chapters transcribed from the project plan, with **16 authored trial lessons**, four per grade. Planned chapters are explicitly labelled; there are no fabricated complete lessons.
- Each lesson has nine teaching sections, two worked examples, five practice questions and three exit questions.
- 128 original questions, bilingual prompts/explanations, three difficulty levels, numeric/fraction, choice, polynomial-expression and matching answers.
- 16 interactive activities, including parameter-driven SVG geometry, six projected 3D solid types, charts, probability, algebra and graphs.
- Three proof templates with hypotheses, ordered reasons, hints and alternative keyboard controls.
- 16 bilingual teacher packs: 96 DOCX and 96 PDF files (plan, worksheet, separate answer guide × two languages). Eight-slide PPTX decks are generated on demand; web presentations retain interaction and answer hiding. PPTX files are editable, but model images are static and answers are not automatically animated.
- Six local STEM scenarios using explicitly hypothetical figures; local feedback export and a proposed community schedule.
- Rule-based skill indicators and prerequisites, local progress, backup/import/erase, and offline caching.

All educational content is **pending teacher review**. The long-term 120–160 lessons and 1,200–2,000 questions in the plan are targets, not completed output. This code implements the trial release and a structure for staged publishing.

## Static hosting

Push this directory's contents to the repository root, then configure GitHub Pages: **Deploy from a branch → main → /(root)**. `.nojekyll` is included. There is no server-side application, secret, login, AI API or database. Hash routes survive refresh on project Pages URLs. The Node server is a local preview tool only.

Optional Render Static Site metadata is provided in `render.yaml`; GitHub Pages is the documented primary path. No live deployment was created during delivery.

## Source layout

| Path | Purpose |
| --- | --- |
| `index.html`, `styles.css`, `app.mjs` | App shell, responsive styles, eight modules and UI state |
| `engine.mjs` | Safe answer parsing, scoring, skill indicators, prerequisites and validation |
| `models/index.mjs` | Reusable SVG model renderers and controls |
| `data/lessons.json` | Bilingual lesson content and metadata |
| `data/questions.json` | Questions, solutions, review prompts and approval status |
| `data/curriculum.json` | Full planned chapter frame and available lesson links |
| `resources/grade-6` … `grade-9` | Downloadable teacher material, separated into vi/en |
| `export-pptx.mjs` | Client-side editable PowerPoint exporter |
| `assets/fonts` | Bundled Nunito font and SIL OFL licence |
| `assets/vendor` | Local KaTeX and PptxGenJS distributions and licences |
| `sw.js` | Versioned application cache; resource files cached when requested |
| `scripts` | Optional content and DOCX regeneration tools; browser tests |
| `tests` | Node's built-in test runner suites |

## Editing and review

The browser reads the JSON files directly. No framework or compilation is needed. To revise a lesson, update its lesson JSON entry, questions, related resources and dates together. IDs link curriculum → lesson → questions → models → downloads. Keep IDs stable when students already have progress stored.

For scripted rebuilding, `python scripts/build_content.py` uses Python's standard library and the bundled `scripts/curriculum-source.json`; it **overwrites** the three generated JSON files. Edit the builder when using it as the source of truth. Alternatively edit JSON directly and do not rerun the builder. The original user DOCX is not required to run or regenerate the application.

`python scripts/build_resources.py` optionally regenerates the 96 DOCX files and requires `python-docx` (`python -m pip install python-docx`). It does not convert PDFs. Export matching PDFs with Word or LibreOffice after editing and inspect the rendered pages. Pre-generated files are included, so these tools are not needed for normal use.

Review status values are `draft`, `pending`, `approved`, `published`, `needs_changes`. Existing records use `pending`. Approval must be recorded by an actual reviewer after verifying curriculum fit, examples, answers and accessibility. The worksheet generator excludes draft/pending content by default; a deliberate draft opt-in is available for testing. A user's local worksheet review checkbox does not change the question bank approval status.

To add a lesson, add its bilingual data, questions and prerequisite IDs; connect its ID to the matching curriculum chapter; provide all resource files using the existing names; register any new model; regenerate the service worker core list or append new paths and bump its version. Check both languages, mobile layouts, answer checking and downloads. Newly added lessons should also be added to the trial counts if the home page numbers change.

## Tests

```sh
npm run check
npm test
```

These use Node only. Browser tests are optional developer tooling: install Playwright separately (`npm install --no-save playwright`, then `npx playwright install chromium`) and run `node scripts/browser-test.mjs`. Do not commit node_modules. `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` can point to existing installations. The script starts and stops its own preview server. See `TEST_REPORT.md` for the actual delivered validation.

## Limits and data handling

Progress lives under `mathbridge-thcs-v1` in LocalStorage on the current origin. Language preferences also stay local. Exported backups include responses and notes; review before sharing. Legacy `mathbridge-v1` data can be exported separately and is not merged into the new grade structure. No student identifiers are requested, no analytics are transmitted and no feedback is automatically sent.

“Math AI” uses explicit heuristics, not machine learning. Latest answers to distinct questions determine indicators. A wrong answer produces a skill-review prompt, not a diagnosis. The threshold is configurable from 5 to 20; a skill currently has eight questions, so a threshold over eight intentionally produces insufficient evidence.

Free-form proofs and open responses are not automatically graded. Algebra checking supports one-variable polynomials up to degree four, with division by nonzero constants; it is not a general computer algebra system. A 1e-6 tolerance is used for numeric answers.

Solid models are lightweight SVG projections, not a full geometry editor. Only the cuboid has an implemented net; the sphere explicitly has no exact flat net. Other net types, full triangle construction tools and automatic weekly challenge rotation remain future work. Generated worksheet exports provide browser printing to PDF and editable HTML; the fixed teacher packs supply DOCX files. No formal examination bank or reviewed curriculum alignment is claimed.

## Attribution

Code and original draft learning content were produced with AI assistance for the MathBridge project. Project originator: Lê Nguyễn Mỹ Linh, Lam Son High School, Thanh Hoa. No third-party endorsement, teacher sign-off or measured community impact is implied.

Original learning resources are labelled CC BY 4.0. Retain attribution and the pending-review notice when sharing drafts. Third-party assets retain their own licences: Nunito (SIL OFL), KaTeX (MIT), PptxGenJS (MIT; includes its upstream bundled dependencies). No textbook pages or paid learning resources are copied into the project.
