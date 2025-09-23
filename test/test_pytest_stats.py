
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from src.stats_processor import (
    calculate_mean, calculate_median, calculate_variance, 
    calculate_std_dev, normalize_data
)

def test_calculate_mean():
    assert calculate_mean([1, 2, 3, 4, 5]) == 3.0
    assert calculate_mean([10, 20, 30]) == 20.0
    assert calculate_mean([5]) == 5.0
    
    with pytest.raises(ValueError):
        calculate_mean([])

def test_calculate_median():
    assert calculate_median([1, 2, 3, 4, 5]) == 3
    assert calculate_median([1, 2, 3, 4]) == 2.5
    assert calculate_median([5, 1, 3, 2, 4]) == 3
    
    with pytest.raises(ValueError):
        calculate_median([])

def test_calculate_variance():
    # Test with known values
    data = [2, 4, 6, 8, 10]
    assert abs(calculate_variance(data) - 10.0) < 0.001
    
    with pytest.raises(ValueError):
        calculate_variance([5])  # Single value
    
    with pytest.raises(ValueError):
        calculate_variance([])  # Empty list

def test_calculate_std_dev():
    data = [2, 4, 6, 8, 10]
    assert abs(calculate_std_dev(data) - 3.162) < 0.01
    
    # Test perfect uniformity
    uniform_data = [5, 5, 5, 5]
    assert calculate_std_dev(uniform_data) == 0.0

def test_normalize_data():
    data = [1, 2, 3, 4, 5]
    normalized = normalize_data(data)
    
    # Check mean is approximately 0
    assert abs(sum(normalized) / len(normalized)) < 0.0001
    
    # Check standard deviation is approximately 1
    mean_norm = sum(normalized) / len(normalized)
    variance_norm = sum((x - mean_norm) ** 2 for x in normalized) / (len(normalized) - 1)
    assert abs(variance_norm - 1.0) < 0.0001
    
    with pytest.raises(ValueError):
        normalize_data([5])  # Single value
