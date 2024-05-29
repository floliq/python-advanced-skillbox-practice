"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""

import unittest
from hw1_registration import app


class TestRegistration(unittest.TestCase):

    def setUp(self) -> None:
        app.config['TESTING'] = True
        app.config['DEBUG'] = True
        app.config["WTF_CSRF_ENABLED"] = False
        self.url = "/registration"
        self.app = app.test_client()
        self.data = dict(
            email='enboikovlad@gmail.com',
            phone=9991234567,
            name='Vladislav',
            address='Minsk',
            index=123,
            comment='Тестовый коммент'
        )

    def test_valid_email(self):
        self.data['email'] = 'enboikovlad@gmail.com'
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue(self.data['email'] in response_text)
        self.assertTrue(response.status_code == 200)

    def test_empty_email(self):
        self.data['email'] = ''
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('Invalid input' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_wrong_email(self):
        self.data['email'] = 'enboikovladgmail.com'
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('Invalid input' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_correct_phone(self):
        self.data['phone'] = 9991234567
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue(str(self.data['phone']) in response_text)
        self.assertTrue(response.status_code == 200)

    def test_empty_phone(self):
        self.data['phone'] = None
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('Invalid input' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_long_phone(self):
        self.data['phone'] = 999123456712
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('Invalid input' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_short_phone(self):
        self.data['phone'] = 99912
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('Invalid input' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_ok_data(self):
        response = self.app.post(self.url, data=self.data)
        self.assertTrue(response.status_code == 200)

    def test_empty_name(self):
        self.data['name'] = ''
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('This field is required.' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_empty_address(self):
        self.data['address'] = ''
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('This field is required.' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_empty_index(self):
        self.data['index'] = None
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('This field is required.' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_invalid_index(self):
        self.data['index'] = 'sadasd'
        response = self.app.post(self.url, data=self.data)
        response_text = response.data.decode()
        self.assertTrue('Not a valid integer value.' in response_text)
        self.assertTrue(response.status_code == 400)

    def test_correct_comment(self):
        self.data['comment'] = 'Тестовый'
        response = self.app.post(self.url, data=self.data)
        self.assertTrue(response.status_code == 200)

    def test_empty_comment(self):
        self.data['comment'] = ''
        response = self.app.post(self.url, data=self.data)
        self.assertTrue(response.status_code == 200)


if __name__ == '__main__':
    unittest.main()
