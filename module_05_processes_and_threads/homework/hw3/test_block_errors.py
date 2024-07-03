import unittest
from block_errors import BlockErrors

class TestBlockErrors(unittest.TestCase):

    def test_divide_by_zero(self):
        err_types = {ZeroDivisionError, TypeError}
        with BlockErrors(err_types):
            a = 1 / 0
        self.assertTrue(True)

    def test_divide_by_str_zero(self):
        with self.assertRaises(TypeError):
            err_types = {ZeroDivisionError}
            with BlockErrors(err_types):
                a = 1 / '0'

    def test_inside_outside_block(self):
        outer_err_types = {TypeError}
        with BlockErrors(outer_err_types):
            inner_err_types = {ZeroDivisionError}
            with BlockErrors(inner_err_types):
                a = 1 / '0'
        self.assertTrue(True)

    def test_global_block(self):
        err_types = {Exception}
        with BlockErrors(err_types):
            a = 1 / '0'
        self.assertTrue(True)


if __name__ == '__main__':
    unittest.main()
