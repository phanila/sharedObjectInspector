# Shared Object Inspector
A minimal Python utility for listing exported functions from Linux `.so` files using `nm`.

This project contains two files:

- **`shared_object_inspector.py`** — the tool that calls `nm` and extracts exported function names  
- **`test.py`** — a unittest suite that verifies the tool works correctly by compiling small C libraries on the fly

The goal is to provide a simple, reliable way to inspect exported native functions from a shared library.

---

## Features

- Uses `nm -D --defined-only` to list exported functions  
- Returns a sorted list of function names  
- Detects missing `.so` files  
- Detects when `nm` fails (invalid ELF, permission issues, etc.)  
- Includes a test suite that:
  - compiles temporary C files into `.so` libraries  
  - checks exported vs. non-exported symbols  
  - verifies error handling  


---

## Requirements

You need:

- Python 3  
- GCC (for compiling test libraries)  
- `nm` (part of `binutils`)

---

## Running the Tests

The test suite automatically:

- creates a temporary directory  
- writes small C files  
- compiles them into `.so` libraries  
- runs the inspector  
- checks the results  

Run all tests with:

```bash
python3 -m unittest
```


