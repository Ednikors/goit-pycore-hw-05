import re
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    Extracts all valid floating-point numbers from the given text.
    
    The function identifies numbers that are clearly separated by spaces,
    treating them as income values. It uses regular expressions to find
    both integer and decimal numbers.
    
    Args:
        text (str): Input text containing numbers separated by spaces
        
    Yields:
        float: Each valid number found in the text
        
    """
    # Regular expression pattern to match valid numbers
    # \b ensures word boundaries (numbers separated from text)
    # \d+ matches one or more digits
    # (?:\.\d+)? optionally matches decimal point and digits
    pattern = r'\b\d+(?:\.\d+)?\b'
    
    # Find all numbers matching the pattern
    for match in re.finditer(pattern, text):
        # Convert matched string to float and yield it
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """
    Calculates the total sum of all numbers in the text.
    
    Uses the provided generator function to extract numbers from the text
    and returns their sum as the total profit.
    
    Args:
        text (str): Input text containing income values
        func (Callable): Generator function that extracts numbers from text
        
    Returns:
        float: Total sum of all numbers found in the text
    """
    # Sum all numbers yielded by the generator function
    return sum(func(text))


if __name__ == "__main__":
    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    total_income = sum_profit(text, generator_numbers)
    
    # Display the result
    print(f"Input text:\n{text}")
    print(f"\nExtracted income values:")
    
    # Show individual values for clarity
    for value in generator_numbers(text):
        print(f"  ${value:.2f}")
    
    print(f"\nTotal income: ${total_income:.2f}")
    
    print("\n" + "="*60)
    
    test1 = "Income: 500.50 and 750.25 were received"
    result1 = sum_profit(test1, generator_numbers)
    print(f"\nTest 1: {test1}")
    print(f"Total: ${result1:.2f}")
    
    test2 = "Q1: 1000 Q2: 2000.50 Q3: 1500.75 Q4: 3000.25"
    result2 = sum_profit(test2, generator_numbers)
    print(f"\nTest 2: {test2}")
    print(f"Total: ${result2:.2f}")
    
    test3 = "No income values in this text"
    result3 = sum_profit(test3, generator_numbers)
    print(f"\nTest 3: {test3}")
    print(f"Total: ${result3:.2f}")
    
    test4 = "Received 100 dollars, then 200.50 more, and finally 300.75"
    result4 = sum_profit(test4, generator_numbers)
    print(f"\nTest 4: {test4}")
    print(f"Total: ${result4:.2f}")
    