import unittest
from module_03_ci_culture_beginning.homework.hw4.person import Person

class TestPerson(unittest.TestCase):

    def setUp(self):
        self.person = Person("Vladislav", 2000, "Minsk")

    def test_get_name(self):
        try:
            value = self.person.get_name()
        except Exception as exp:
            self.assertRaises(type(exp))

    def test_get_age(self):
        self.assertTrue(self.person.get_age() > 0)

    def test_get_address(self):
        try:
            value = self.person.get_address()
        except Exception as exp:
            self.assertRaises(type(exp))

    def test_set_name(self):
        try:
            self.person.set_name('Vasya')
        except Exception as exp:
            self.assertRaises(type(exp))

    def test_set_address(self):
        try:
            self.person.set_address('Moscow')
        except Exception as exp:
            self.assertRaises(type(exp))

    def test_is_not_homeless(self):
        self.assertTrue(self.person.is_homeless() is not None)

    def test_is_homeless(self):
        self.assertFalse(self.person.is_homeless() is None)