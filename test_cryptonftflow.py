# test_cryptonftflow.py
"""
Tests for CryptoNFTFlow module.
"""

import unittest
from cryptonftflow import CryptoNFTFlow

class TestCryptoNFTFlow(unittest.TestCase):
    """Test cases for CryptoNFTFlow class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTFlow()
        self.assertIsInstance(instance, CryptoNFTFlow)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTFlow()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
