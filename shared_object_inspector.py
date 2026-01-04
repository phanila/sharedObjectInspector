import subprocess
import shutil
import os


class SharedObjectInspector:
    """Utility for inspecting exported functions from Linux shared objects using nm."""

    def __init__(self):
        self.nm_path = shutil.which("nm")
        if not self.nm_path:
            raise RuntimeError("The 'nm' tool is required but not installed on this system.")

    def list_exported_functions(self, so_path: str):
        """
        Returns a list of exported function names from a .so file.
        Uses: nm -D --defined-only
        """
        if not os.path.exists(so_path):
            raise FileNotFoundError(f"Shared object not found: {so_path}")

        result = subprocess.run(
            [self.nm_path, "-D", "--defined-only", so_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )

        if result.returncode != 0:
            raise RuntimeError( f"'nm' failed with exit code {result.returncode}: {result.stderr.strip()}" )

        functions = []
        for line in result.stdout.splitlines():
            parts = line.split()
            # Expected format: <address> <symbol_type> <name>
            if len(parts) == 3:
                _, symbol_type, name = parts
                if symbol_type.lower() == "t":  # T = function in text section
                    functions.append(name)

        return sorted(functions)
