from django.test import TestCase


class StudentApiTests(TestCase):
    def test_student_list(self):
        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, 200)
    def test_health_check(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})