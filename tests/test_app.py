import unittest
import os
from unittest.mock import patch
from src.app import get_status


class TestApplication(unittest.TestCase):

    @patch.dict(os.environ, {
        "APP_ENV": "testing",
        "APP_VERSION": "1.0.0"
    })
    def test_status(self):
        result = get_status()

        self.assertEqual(result["environment"], "testing")
        self.assertEqual(result["version"], "1.0.0")
        self.assertEqual(result["status"], "running")

    def test_default_values(self):
        with patch.dict(os.environ, {}, clear=True):
            result = get_status()

        self.assertEqual(result["environment"], "development")
        self.assertEqual(result["version"], "0.1.0")

    def test_application_name(self):
        result = get_status()

        self.assertEqual(
            result["application"],
            "Lab 022 Advanced Jenkins"
        )


if __name__ == "__main__":
    unittest.main()

