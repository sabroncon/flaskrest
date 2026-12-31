# test_flaskrest.py
"""
Tests for flaskrest module.
"""

import unittest
from flaskrest import flaskrest

class Testflaskrest(unittest.TestCase):
    """Test cases for flaskrest class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = flaskrest()
        self.assertIsInstance(instance, flaskrest)
        
    def test_run_method(self):
        """Test the run method."""
        instance = flaskrest()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
