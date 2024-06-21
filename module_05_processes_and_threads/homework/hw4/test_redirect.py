import unittest
from redirect import Redirect

class TestRedirect(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.stdout_text = 'stdout text'
        cls.stderr_text = 'stderr text'

    def test_stdout_stderr(self):
        with open('stdout.txt', 'w') as stdout_file, open('stderr.txt', 'w') as stderr_file:
            with Redirect(stdout=stdout_file, stderr=stderr_file):
                print(self.stdout_text)
                raise Exception(self.stderr_text)
        with open('stdout.txt', 'r') as stdout_file, open('stderr.txt', 'r') as stderr_file:
            stdout = stdout_file.read()
            stderr = stderr_file.read()
        self.assertTrue(self.stdout_text in stdout)
        self.assertTrue(self.stderr_text in stderr)

    def test_stdout_only(self):
        with open('stdout.txt', 'w') as stdout_file:
            with Redirect(stdout=stdout_file):
                print(self.stdout_text)
        with open('stdout.txt', 'r') as stdout_file:
            stdout = stdout_file.read()
        self.assertTrue(self.stdout_text in stdout)

    def test_stderr_only(self):
        with open('stderr.txt', 'w') as stderr_file:
            with Redirect(stderr=stderr_file):
                raise Exception(self.stderr_text)
        with open('stderr.txt', 'r') as stderr_file:
            stderr = stderr_file.read()
        self.assertTrue(self.stderr_text in stderr)

    def test_empty_std(self):
        with self.assertRaises(Exception):
            with open('stdout.txt', 'w') as stdout_file, open('stderr.txt', 'w') as stderr_file:
                with Redirect():
                    print(self.stdout_text)
                    raise Exception(self.stderr_text)
        with open('stdout.txt', 'r') as stdout_file, open('stderr.txt', 'r') as stderr_file:
            stdout = stdout_file.read()
            stderr = stderr_file.read()
        self.assertFalse(self.stdout_text in stdout)
        self.assertFalse(self.stderr_text in stderr)


if __name__ == '__main__':
    unittest.main()
    # with open('test_results.txt', 'a') as test_file_stream:
    #     runner = unittest.TextTestRunner(stream=test_file_stream)
    #     unittest.main(testRunner=runner)
