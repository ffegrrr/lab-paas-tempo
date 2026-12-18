import unittest
from app import app, VERSION


class TestTempo(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_quarter(self):
        self.assertIn("500 <small>мс", self.client.get("/").get_data(as_text=True))
        self.assertIn("750 <small>мс", self.client.get("/?bpm=80").get_data(as_text=True))

    def test_limits(self):
        for bpm in ("0", "19", "401", "abc", ""):
            self.assertEqual(self.client.get("/?bpm=" + bpm).status_code, 400)
        for bpm in (20, 400):
            self.assertEqual(self.client.get(f"/?bpm={bpm}").status_code, 200)

    def test_health(self):
        self.assertEqual(self.client.get("/health").json, {"status": "ok", "version": VERSION})
