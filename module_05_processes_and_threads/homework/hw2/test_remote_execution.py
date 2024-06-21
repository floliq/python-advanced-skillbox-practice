import unittest
from remote_execution import app


class TestRemoteExecution(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = True
        app.config["WTF_CSRF_ENABLED"] = False
        self.url = '/run_code'
        self.app = app.test_client()
        self.data = dict(
            code="print('hello')",
            timeout=5,
        )

    def test_valid_data(self):
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('hello' in response_text)
        self.assertTrue('was_killed: False' in response_text)
        self.assertTrue(response.status_code == 200)

    def test_valid_data_with_timeout(self):
        self.data = dict(
            code="import time; time.sleep(5)",
            timeout=2,
        )
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('stdout: ,' in response_text)
        self.assertTrue('was_killed: True' in response_text)
        self.assertTrue(response.status_code == 200)

    def test_invalid_code(self):
        self.data['code'] = 'print('
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('SyntaxError' in response_text)
        self.assertTrue(response.status_code == 200)

    def test_invalid_timeout(self):
        self.data['timeout'] = 'sdada'
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('Bad Request' in response_text)
        self.assertTrue(response.status_code == 400)


if __name__ == '__main__':
    unittest.main()
