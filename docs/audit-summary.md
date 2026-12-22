# Audit summary: four open-source presentation skills

Read-only audit on 2026-12-22 (shallow clones; no repository scripts
were run, nothing was installed). Each candidate was scored 0–2 on
six dimensions — trigger accuracy, executability, evidence
requirement, cost & permissions, safety boundary, fit & overlap —
for a maximum of 12. Verdict for all four: **absorb the method, do
not install the package.**

| Repository | License | Size | Score /12 | Verdict |
|---|---|---|---|---|
| hugohe3/ppt-master | MIT | ~85 MB, 563 scripts | 9 | Absorb method |
| op7418/guizang-ppt-skill | AGPL-3.0 | ~6.1 MB, 43 files | 10 | Method inspiration only |
| zarazhangrui/frontend-slides | MIT | ~3.8 MB, 163 files | 8 | Absorb method |
| lewislulu/html-ppt-skill | MIT | ~11 MB, 239 files | 9 | Absorb method (partial) |

## Findings

- **ppt-master (2/2/2/1/1/1)** — the quality bar for native editable
  PPTX. Points lost for heavy optional dependencies (including an
  AGPL-licensed PDF library), image-generation backends that send
  prompts to third-party APIs and read API keys from `.env`
  (functional and opt-in, not silent exfiltration), and a
  self-updater (`git pull` + `pip`).
- **guizang-ppt-skill (2/2/2/2/1/1)** — two strong HTML style
  systems (editorial magazine, Swiss grid), presenter mode, and
  validation scripts. AGPL-3.0 means method inspiration only; its
  templates also load fonts/scripts from CDNs (including an unpinned
  `lucide@latest`), which weakens offline use and supply-chain
  hygiene.
- **frontend-slides (2/1/1/1/1/2)** — style-preview-first workflow
  and zero-dependency single-file HTML. Its deploy script installs a
  CLI globally and uploads the deck to a production host; PDF export
  needs a heavyweight browser toolchain.
- **html-ppt-skill (1/2/1/2/2/1)** — clean token-driven theming,
  scripts with almost no network use. Trigger description is
  over-broad, and its 36-theme template bulk overlaps the other two
  HTML skills.

None of the four contained code that silently exfiltrates user data
or steals credentials. Their network behavior is explicit
functionality — image generation/search, web fetching, deployment,
CDN fonts — which is exactly why ppt-studio requires explicit user
confirmation before any route that sends content out.

## What ppt-studio kept vs. left out

Kept: scene-first routing; native-object PPTX as the quality bar;
editorial/Swiss HTML style directions with presenter notes;
style-preview-before-building; token-driven theming as a checklist;
outline-first and render-to-verify discipline; Chinese typography
floor.

Left out: all third-party code, templates, and text; heavy optional
dependencies; third-party image-generation and deploy paths;
CDN-loaded assets; self-updaters and sponsor surfaces.
