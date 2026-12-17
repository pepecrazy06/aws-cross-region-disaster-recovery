import hashlib
import io
import os
import unittest
from unittest.mock import patch

with patch.dict(os.environ, AWS_REGION="us-east-1", S3_BUCKET="dr-primary-huy-24110227",
                DB_HOST="test.us-east-1.rds.amazonaws.com"):
    import app


class LocalTest(unittest.TestCase):
    def setUp(self):
        self.c = app.app.test_client()
        self.headers = {"Origin": "http://localhost"}

    def test_health(self):
        self.assertEqual(self.c.get("/health").json["region"], "us-east-1")
        self.assertEqual(self.c.post("/record").status_code, 403)

    @patch("app.query", side_effect=app.pymysql.OperationalError())
    def test_failure(self, query):
        self.assertEqual(self.c.get("/ready").status_code, 503)

    @patch("app.query", return_value=[])
    @patch("app.storage")
    def test_read_write(self, storage, query):
        self.assertEqual(self.c.get("/ready").status_code, 200)
        with patch("app.account_id", return_value="test-account"):
            page = self.c.get("/")
            self.assertEqual(page.status_code, 200)
            self.assertIn(b"test-account", page.data)
            self.assertIn(b"UTC", page.data)
        self.assertEqual(self.c.post("/record", data={"note": "a'b"}, headers=self.headers).status_code, 303)
        sql, params = query.call_args.args
        self.assertNotIn("a'b", sql)
        self.assertEqual(params[2], "a'b")
        self.assertEqual(self.c.post("/upload", data={"file": (io.BytesIO(b"x"), "x")},
                                     headers=self.headers).status_code, 303)
        req = storage.return_value.put_object.call_args.kwargs
        self.assertEqual(req["Metadata"]["sha256"], hashlib.sha256(b"x").hexdigest())
        url = "/download/" + req["Key"][3:]
        for data, expected in [(b"x", 200), (b"y", 502)]:
            storage.return_value.get_object.return_value = dict(Body=io.BytesIO(data), Metadata=req["Metadata"])
            self.assertEqual(self.c.get(url).status_code, expected)
