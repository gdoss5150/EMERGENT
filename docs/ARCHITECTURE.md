# DRIP scene builder architecture

React holds scene options in DripVisualizer. The scene formatter derives a single output string on each render. Preview controls update that same state. Vite bundles only the client. The optional FastAPI status service starts separately and creates a MongoDB client during application startup only when configured.

## Limits

Local status storage has no authentication. Database tests use a fake client. Verify a live local instance separately before relying on storage. Text output never requires the status service.

## Release review

Run the checks in [CONTRIBUTING.md](../CONTRIBUTING.md) from a clean checkout. Check the intended diff, permissions, third-party terms and release notes. Keep the current release available until the new revision passes the same checks. Revert the change by a new commit if it fails. A passing check never publishes a release or changes repository access.
