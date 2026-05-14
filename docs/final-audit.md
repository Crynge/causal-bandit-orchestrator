# Final Audit

## Scope

This audit covers the runnable Python API and Next.js dashboard, plus structural validation of the polyglot repo surfaces.

## Verification checklist

- Python unit tests
- Python compile check
- dashboard typecheck
- dashboard production build
- API smoke test
- browser smoke test with one screenshot

## Results

- `python -m pytest tests -q` -> `3/3` passing
- `python -m compileall services tests causal-estimators sequential-testing interference-gp` -> passing
- `npm --prefix frontend-dashboard run lint` -> passing
- `npm --prefix frontend-dashboard run build` -> passing
- `python tests/api_smoke.py` -> passing
- browser smoke via `with_server.py` against the production dashboard -> passing
- `npm run audit` -> passing

## Screenshot

- `docs/screenshots/control-tower.png`

## Fixes made during verification

- switched the browser smoke from the dev server path to the production `next start` path for a more stable publish-time screenshot
- rebuilt the dashboard after the initial run so a valid `.next/BUILD_ID` existed for the production server

## Dependency note

- `npm audit --prefix frontend-dashboard --omit=dev` reports a **moderate** upstream `next -> postcss` advisory path
- the available automated fix would force-downgrade `next` to `9.3.3`, which is not acceptable for this repo
- the current release keeps Next.js `15.5.18` and documents the advisory instead of applying a breaking downgrade

## Notes

- the Python API and Next.js dashboard are fully runnable
- Rust, Go, Java, Scala, Julia, and C++ assets are included as credible integration surfaces and starter code
- only one screenshot is included in the repository, by design
