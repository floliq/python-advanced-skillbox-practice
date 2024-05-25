import unittest
from python_advanced.module_03_ci_culture_beginning.homework.hw3.accounting import app
from python_advanced.module_03_ci_culture_beginning.homework.hw3.accounting import storage


class TestAccountingAdd(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/add/'
        storage.update()  # todo Чего хотели достичь? Метод update это добавление/изменение записей, а в таком виде
                          #  вызов не имеет смысла. Есть смысл сделать тут либо очистку (чтобы быть увереным, что перед
                          #  каждым тестом storage пуст), либо обновлять словарь тестовыми записями, которые будут
                          #  участвовать в тестах
        # TODO заведите self.storage и присвойте ему импортированное хранилище, это будет не копия (данные передаются
        #  по-ссылке) просто в тестах удобнее использовать именно атрибут

    def test_add_correct_data(self):
        date = '20240101'
        year = int(date[:4])
        month = int(date[4:6])
        money = 100
        storage.setdefault(year, {}).setdefault(month, 0)
        storage[year][month] += money
        response = self.app.get(f'{self.base_url}{date}/{money}')
        response_text = response.data.decode()
        self.assertTrue(str(storage) in response_text)
        self.assertTrue('200' in response_text)

    def test_add_invalid_date_format(self):
        dates = (
            '2024-01-01',
            '20241501',
            'dasdasdas'
        )
        money = 100
        for date in dates:
            response = self.app.get(f"{self.base_url}{date}/{money}")
            response_text = response.data.decode()
            self.assertTrue('Неверно введенные данные' in response_text)


class TestCalculate(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/calculate/'

    def test_calculate_valid_year(self):
        year = 2024
        response = self.app.get(f"{self.base_url}{year}")
        response_text = response.data.decode()
        self.assertTrue('200' in response_text)

    def test_calculate_year_with_empty_data(self):
        year = 2022
        response = self.app.get(f"{self.base_url}{year}")
        response_text = response.data.decode()
        self.assertTrue(f'Не удалось получить расходы за {year} год' in response_text)

    def test_calculate_valid_year_month(self):
        year = 2024
        mouth = 1
        response = self.app.get(f"{self.base_url}{year}/{mouth}")
        response_text = response.data.decode()
        self.assertTrue(f'Расходы за {int(mouth)} месяц и {year} год составляют 200' in response_text)

    def test_calculate_invalid_year_month_with_empty_data(self):
        year = 2015
        mouth = 1
        response = self.app.get(f"{self.base_url}{year}/{mouth}")
        response_text = response.data.decode()
        self.assertTrue(f'Не получилось получить расходы за {mouth} месяц и {year} год' in response_text)










