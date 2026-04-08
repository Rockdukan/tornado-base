from tornado.testing import AsyncHTTPTestCase

from app.application import make_app
from config.settings import Settings


class HealthTestCase(AsyncHTTPTestCase):
    def get_app(self):
        return make_app(
            Settings(
                DEBUG=False,
                HOST="127.0.0.1",
                PORT=0,
                DATABASE_URL="sqlite+aiosqlite:///:memory:",
            ),
        )

    def test_health_ok(self):
        response = self.fetch("/healthz")

        self.assertEqual(response.code, 200)
        self.assertIn(b'"status": "ok"', response.body)
