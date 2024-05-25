import unittest

from module_03_ci_culture_beginning.homework.hw2.decrypt import decrypt

class TestDecode(unittest.TestCase):

    def test_one_dot(self):
        cypher = 'абра-кадабра.'
        expected = 'абра-кадабра'
        with self.subTest(cypher=cypher):
            result = decrypt(cypher)
            self.assertTrue(cypher, expected)

    def test_multiple_dots(self):
        cyphers = (
            'абраа..-кадабра',
            'абраа..-.кадабра',
            'абра--..кадабра',
            'абрау...-кадабра'
        )
        expected = 'абра-кадабра'
        for cypher in cyphers:
            with self.subTest(cypher):
                result = decrypt(cypher)
                self.assertTrue(result, expected)

    def test_empty(self):
        cyphers = (
            'абра........',
            '.',
            '1.......................'
        )
        expected = ''
        for cypher in cyphers:
            with self.subTest(cypher=cypher):
                result = decrypt(cypher)
                print(result)
                self.assertEqual(result, expected)

    def test_letter(self):
        cypher = 'абр......a.'
        expected = 'a'
        with self.subTest(cypher=cypher):
            result = decrypt(cypher)
            self.assertTrue(cypher, expected)

    def test_numbers(self):
        cypher = '1..2.3'
        expected = '23'
        with self.subTest(cypher=cypher):
            result = decrypt(cypher)
            self.assertTrue(cypher, expected)
