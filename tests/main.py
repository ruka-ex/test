"""
Main entry point to run all tests in the tests directory.
Usage: python tests/main.py
"""

import unittest
import sys
import os

def main():
    # Ensure the project root is in sys.path so that imports work
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    # Discover and run all tests in the tests directory
    loader = unittest.TestLoader()
    tests_dir = os.path.dirname(os.path.abspath(__file__))
    top_level_dir = os.path.dirname(tests_dir)
    start_dir = os.path.relpath(tests_dir, top_level_dir)
    suite = loader.discover(start_dir=start_dir,
                            pattern='test_*.py',
                            top_level_dir=top_level_dir)

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Return non-zero exit code if any tests failed
    sys.exit(0 if result.wasSuccessful() else 1)

if __name__ == '__main__':
    main()
