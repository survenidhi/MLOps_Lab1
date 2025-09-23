import math

def calculate_mean(numbers):
    """Calculate the mean of a list of numbers"""
    if not numbers:
        raise ValueError("Cannot calculate mean of empty list")
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    """Calculate the median of a list of numbers"""
    if not numbers:
        raise ValueError("Cannot calculate median of empty list")
    
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    
    if n % 2 == 0:
        return (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
    else:
        return sorted_numbers[n//2]

def calculate_variance(numbers):
    """Calculate the variance of a list of numbers"""
    if len(numbers) < 2:
        raise ValueError("Need at least 2 values to calculate variance")
    
    mean = calculate_mean(numbers)
    return sum((x - mean) ** 2 for x in numbers) / (len(numbers) - 1)

def calculate_std_dev(numbers):
    """Calculate the standard deviation"""
    if len(numbers) < 2:
        raise ValueError("Need at least 2 values to calculate standard deviation")
    return math.sqrt(calculate_variance(numbers))

def normalize_data(numbers):
    """Normalize data using z-score normalization"""
    if len(numbers) < 2:
        raise ValueError("Need at least 2 values to normalize")
    
    mean = calculate_mean(numbers)
    std = calculate_std_dev(numbers)
    
    if std == 0:
        raise ValueError("Cannot normalize data with zero standard deviation")
    
    return [(x - mean) / std for x in numbers]