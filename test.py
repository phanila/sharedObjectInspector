import os
import subprocess
import tempfile
import unittest

from shared_object_inspector import SharedObjectInspector


C_SOURCE = r"""
int foo() { return 1; }
int bar(int x) { return x + 1; }
static int hidden() { return 0; }
"""


class TestSharedObjectInspector(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.so_path = os.path.join(self.temp_dir.name, "libtest.so")
        self.c_path = os.path.join(self.temp_dir.name, "test.c")

        # Write C file
        with open(self.c_path, "w") as f:
            f.write(C_SOURCE)

        # Compile shared library
        subprocess.run(
            ["gcc", "-shared", "-fPIC", self.c_path, "-o", self.so_path],
            check=True
        )

        self.inspector = SharedObjectInspector()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_exported_functions(self):
        functions = self.inspector.list_exported_functions(self.so_path)

        self.assertIn("foo", functions)
        self.assertIn("bar", functions)
        self.assertNotIn("hidden", functions)

        # Ensure sorted output
        self.assertEqual(functions, sorted(functions))

    def test_no_exported_functions(self):
        c_source = r"""
        static int only_internal() { return 42; }
        """

        c_path = os.path.join(self.temp_dir.name, "no_exports.c")
        so_path = os.path.join(self.temp_dir.name, "libnoexports.so")

        with open(c_path, "w") as f:
            f.write(c_source)

        subprocess.run(
            ["gcc", "-shared", "-fPIC", c_path, "-o", so_path],
            check=True
        )

        functions = self.inspector.list_exported_functions(so_path)

        self.assertEqual(functions, [])

    def test_missing_file(self):
        missing_path = os.path.join(self.temp_dir.name, "does_not_exist.so")

        with self.assertRaises(Exception):
            self.inspector.list_exported_functions(missing_path)


if __name__ == "__main__":
    unittest.main()
