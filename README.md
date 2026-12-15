# DRIP scene builder

A React study for composing a photograph from character details, a location, wardrobe, a vehicle and a camera. For the smaller standalone studio use [DRIP Visualizer](https://github.com/gdoss5150/dwd-drip-visualizer6.3). This prototype remains separate while its catalogs and attribution are reviewed.

## Run locally

Use Node 24 and npm. From this repository run the following commands.

```sh
cd frontend
npm ci --ignore-scripts
npm start
```

Open the local address Vite prints. Choose **Randomize All**. Try a different lens, mood or aspect ratio under **Prompt Preview**. **Save** downloads the current text. A clipboard permission may be needed for **Copy**. Run `npm run build` to create the static files in `frontend/dist/`.

The visualizer works without a backend or account. No analytics are initialized by the app. Never put secrets into browser settings.

## Optional status API

In a Python 3.12 virtual environment, run the following from the repository root.

```sh
python -m pip install -r backend/requirements-test.txt
python -m unittest discover
python -m uvicorn backend.server:app --host 127.0.0.1
```

The health endpoint is `/api/`. Without MongoDB settings the status routes return 503. A local MongoDB instance can be configured using a private copy of `backend/.env.example` named `backend/.env`. Use synthetic names. The API has no authentication. Keep it on loopback.

[Architecture](docs/ARCHITECTURE.md) · [Tests and contributions](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md)

No project license file was present in the reviewed revision. Confirm rights with the owner before redistribution.
