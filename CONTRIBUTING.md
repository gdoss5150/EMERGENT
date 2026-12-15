# Contributing to DRIP scene builder

Keep the browser compiler usable without the status API.

1. Start from the current default branch. Use a focused topic branch and synthetic test data.
2. Follow the README to reproduce the behavior. Include a minimal regression test and update the changelog when behavior changes.
3. Run the checks below from the repository root. Report failures and skipped checks. For a UI change include the browser, screen width and a keyboard or touch walkthrough.
4. Open a pull request with a clear rollback path. Keep credentials, private work and generated caches out of the diff. Describe the origin and terms of any third-party content.

```sh
node --test tests/scene.test.mjs
python -m pip install -r backend/requirements-test.txt
python -m unittest discover
npm ci --prefix frontend --ignore-scripts
npm run build --prefix frontend
```

Read [security reporting](SECURITY.md) before reporting a vulnerability. Check licensing with the owner before redistributing work. This guide grants no additional rights.
