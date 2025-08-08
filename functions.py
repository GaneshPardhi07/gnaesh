def fibonacci_series_1_to_1000():
    """
    Generate Fibonacci series from 1 to 1000.
    
    Returns:
        list: A list containing all Fibonacci numbers between 1 and 1000 (inclusive)
    """
    fib_series = []
    a, b = 0, 1
    
    while b <= 1000:
        if b >= 1:  # Only include numbers >= 1
            fib_series.append(b)
        a, b = b, a + b
    
    return fib_series

def fibonacci_generator(max_value):
    """
    Generic Fibonacci generator up to max_value.
    
    Args:
        max_value (int): Maximum value for the Fibonacci sequence
        
    Returns:
        list: Fibonacci numbers up to max_value
    """
    fib_series = []
    a, b = 0, 1
    
    while b <= max_value:
        fib_series.append(b)
        a, b = b, a + b
    
    return fib_series

# Test the function
if __name__ == "__main__":
    result = fibonacci_series_1_to_1000()
    print("Fibonacci series from 1 to 1000:")
    print(result)
    print(f"Total numbers: {len(result)}")
