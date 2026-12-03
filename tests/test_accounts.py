import unittest

from app import create_app
from app.routes import reset_accounts


class AccountsTestCase(unittest.TestCase):
    def setUp(self):
        reset_accounts()
        self.app = create_app({
            "TESTING": True,
            "CORS_ORIGINS": ["http://localhost:3000"],
        })
        self.client = self.app.test_client()

    def create_sample(self):
        response = self.client.post(
            "/accounts",
            json={"name": "Ayesha Khan", "email": "ayesha@example.com"},
        )
        self.assertEqual(response.status_code, 201)
        return response.get_json()

    def test_health(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_create_account(self):
        account = self.create_sample()
        self.assertEqual(account["id"], 1)

    def test_create_requires_fields(self):
        self.assertEqual(
            self.client.post("/accounts", json={"name": "Ayesha"}).status_code,
            400,
        )

    def test_list_accounts(self):
        self.create_sample()
        self.assertEqual(len(self.client.get("/accounts").get_json()), 1)

    def test_read_account(self):
        account = self.create_sample()
        response = self.client.get("/accounts/{}".format(account["id"]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["email"], "ayesha@example.com")

    def test_read_missing_account(self):
        self.assertEqual(self.client.get("/accounts/999").status_code, 404)

    def test_update_account(self):
        account = self.create_sample()
        response = self.client.put(
            "/accounts/{}".format(account["id"]),
            json={"name": "Ayesha Malik", "email": "ayesha.malik@example.com"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["name"], "Ayesha Malik")

    def test_delete_account(self):
        account = self.create_sample()
        response = self.client.delete("/accounts/{}".format(account["id"]))
        self.assertEqual(response.status_code, 204)
        self.assertEqual(
            self.client.get("/accounts/{}".format(account["id"])).status_code,
            404,
        )

    def test_security_headers(self):
        response = self.client.get("/")
        self.assertIn("X-Frame-Options", response.headers)
        self.assertIn("X-Content-Type-Options", response.headers)

    def test_cors_allowed_origin(self):
        response = self.client.get(
            "/accounts", headers={"Origin": "http://localhost:3000"}
        )
        self.assertEqual(
            response.headers.get("Access-Control-Allow-Origin"),
            "http://localhost:3000",
        )


if __name__ == "__main__":
    unittest.main()
