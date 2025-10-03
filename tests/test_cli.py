import unittest
import subprocess
import sys
import os

PY = sys.executable
SCRIPT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'cli.py'))


def run(args, input=None):
    proc = subprocess.Popen([PY, SCRIPT] + args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    out, err = proc.communicate(input)
    return proc.returncode, out, err


class TestCLI(unittest.TestCase):
    def test_arg_print(self):
        rc, out, err = run(['hello', 'world'])
        self.assertEqual(rc, 0)
        self.assertEqual(out, 'hello world\n')

    def test_stdin_print(self):
        rc, out, err = run([], input='from stdin\n')
        self.assertEqual(rc, 0)
        self.assertEqual(out, 'from stdin\n')

    def test_no_newline(self):
        rc, out, err = run(['-n', 'one', 'two'])
        self.assertEqual(rc, 0)
        self.assertEqual(out, 'one two')


if __name__ == '__main__':
    unittest.main()
