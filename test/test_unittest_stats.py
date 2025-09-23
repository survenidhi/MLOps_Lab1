
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from src.stats_processor import (
    calculate_mean, calculate_median, calculate_variance, 
    calculate_std_dev, normalize_data
)

class TestStatsProcessor(unittest.TestCase):
    
    def test_calculate_mean(self):
        self.assertEqual(calculate_mean([1, 2, 3, 4, 5]), 3.0)
        self.assertEqual(calculate_mean([10, 20, 30]), 20.0)
        self.assertEqual(calculate_mean([5]), 5.0)
        
        with self.assertRaises(ValueError):
            calculate_mean([])
    
    def test_calculate_median(self):
        self.assertEqual(calculate_median([1, 2, 3, 4, 5]), 3)
        self.assertEqual(calculate_median([1, 2, 3, 4]), 2.5)
        self.assertEqual(calculate_median([5, 1, 3, 2, 4]), 3)
        
        with self.assertRaises(ValueError):
            calculate_median([])
    
    def test_calculate_variance(self):
        data = [2, 4, 6, 8, 10]
        self.assertAlmostEqual(calculate_variance(data), 10.0, places=3)
        
        with self.assertRaises(ValueError):
            calculate_variance([5])
        
        with self.assertRaises(ValueError):
            calculate_variance([])
    
    def test_calculate_std_dev(self):
        data = [2, 4, 6, 8, 10]
        self.assertAlmostEqual(calculate_std_dev(data), 3.162, places=2)
        
        uniform_data = [5, 5, 5, 5]
        self.assertEqual(calculate_std_dev(uniform_data), 0.0)
    
    def test_normalize_data(self):
        data = [1, 2, 3, 4, 5]
        normalized = normalize_data(data)
        
        # Check mean is approximately 0
        mean_normalized = sum(normalized) / len(normalized)
        self.assertAlmostEqual(mean_normalized, 0.0, places=4)
        
        with self.assertRaises(ValueError):
            normalize_data([5])

if __name__ == '__main__':
    unittest.main()
