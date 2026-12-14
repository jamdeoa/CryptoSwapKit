# test_cryptoswapkit.py
"""
Tests for CryptoSwapKit module.
"""

import unittest
from cryptoswapkit import CryptoSwapKit

class TestCryptoSwapKit(unittest.TestCase):
    """Test cases for CryptoSwapKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoSwapKit()
        self.assertIsInstance(instance, CryptoSwapKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoSwapKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
