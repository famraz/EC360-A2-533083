import unittest
import auth_service


class TestRegistration(unittest.TestCase):
    def setUp(self):
        auth_service.users.clear()

    def test_successful_registration(self):
        user = auth_service.register_user("a@example.com", "strongpass1")
        self.assertFalse(user["verified"])

    def test_invalid_email(self):
        with self.assertRaises(ValueError):
            auth_service.register_user("not-an-email", "strongpass1")

    def test_short_password(self):
        with self.assertRaises(ValueError):
            auth_service.register_user("b@example.com", "123")

    def test_duplicate_email(self):
        auth_service.register_user("c@example.com", "strongpass1")
        with self.assertRaises(ValueError):
            auth_service.register_user("c@example.com", "strongpass1")


if __name__ == "__main__":
    unittest.main()