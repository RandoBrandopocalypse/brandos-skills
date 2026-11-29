# Releasing

1. `python3 -m unittest discover -s tests` passes (it runs `scripts/check_skills.py`).
2. `python3 scripts/build_zip.py` writes `dist/<skill>.zip`, one per skill folder. The build is deterministic, so the same tree gives the same bytes; CI also uploads the ZIPs as a workflow artifact named `skill-zips`.
3. A person (not an agent) creates the GitHub release, attaches the ZIPs from step 2, and writes the notes. Tags and releases are never created automatically.
