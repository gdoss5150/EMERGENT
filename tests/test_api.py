import unittest
from unittest.mock import AsyncMock, MagicMock

from fastapi.testclient import TestClient
from pymongo.errors import ServerSelectionTimeoutError

from backend.server import create_app


class StatusTests(unittest.TestCase):
    def test_local_only(self):
        with TestClient(create_app({})) as client:
            res = client.get("/api/", headers={"Origin": "https://example.org"})
            self.assertEqual(res.status_code, 200)
            self.assertNotIn("access-control-allow-origin", res.headers)
            self.assertEqual(client.get("/api/status").status_code, 503)
            for value in ["", "   ", "a"*81]:
                self.assertEqual(client.post("/api/status", json={"client_name": value}).status_code, 422)

    def test_store_lifecycle(self):
        mongo = MagicMock()
        mongo.close = AsyncMock()
        checks = mongo["local"].status_checks
        checks.insert_one = AsyncMock()
        checks.find.return_value.to_list = AsyncMock()
        app = create_app({"MONGO_URL": "unused", "DB_NAME": "local"}, lambda *a, **kw: mongo)
        with TestClient(app) as client:
            item = client.post("/api/status", json={"client_name": "phone"}).json()
            self.assertEqual(item["client_name"], "phone")
            checks.find.return_value.to_list.return_value = [checks.insert_one.call_args.args[0]]
            self.assertEqual(client.get("/api/status").json(), [item])
            checks.insert_one.side_effect = ServerSelectionTimeoutError("private diagnostics")
            error = client.post("/api/status", json={"client_name": "phone"})
            self.assertEqual(error.status_code, 503)
            self.assertNotIn("diagnostics", error.text)
        mongo.close.assert_awaited_once()
