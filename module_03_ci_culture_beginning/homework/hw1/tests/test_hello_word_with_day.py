import unittest
from freezegun import freeze_time
import datetime
from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app

GREETINGS = {
    0: 'Хорошего понедельника',
    1: 'Хорошего вторника',
    2: 'Хорошей среды',
    3: 'Хорошего четверга',
    4: 'Хорошей пятницы',
    5: 'Хорошей субботы',
    6: 'Хорошего воскресенья'
}

class TestMaxNumberApp(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/hello-world/'

    def test_can_get_correct_username(self):
        username = 'username'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        self.assertTrue(username in response_text)

    @freeze_time(datetime.date.today())
    def test_can_get_correct_day(self):
        username = 'username'
        for i in range(7):
            day = datetime.timedelta(days=i)
            data = datetime.datetime.now() + day
            weekday = data.weekday()
            with freeze_time(data) as frozen_datetime:
                response = self.app.get(self.base_url + username)
                response_text = response.data.decode()
                self.assertTrue(GREETINGS[weekday] in response_text)
            self.assertNotEqual(username, GREETINGS[weekday])



