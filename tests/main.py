import sys                                                                                                                                                                                                                                                 
from gui import run_gui                                                                                                                                                                                                                                    
                                                                                                                                                                                                                                                           
if __name__ == "__main__":                                                                                                                                                                                                                                 
    try:                                                                                                                                                                                                                                                   
        run_gui()                                                                                                                                                                                                                                          
    except Exception as e:                                                                                                                                                                                                                                 
        print(f"程序运行出错: {e}")                                                                                                                                                                                                                        
        sys.exit(1)"""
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
    suite = loader.discover(start_dir=os.path.dirname(os.path.abspath(__file__)),
                            pattern='test_*.py',
                            top_level_dir=project_root)

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Return non-zero exit code if any tests failed
    sys.exit(0 if result.wasSuccessful() else 1)

if __name__ == '__main__':
    main()
