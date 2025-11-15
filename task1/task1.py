def caching_fibonacci():
    """
    Creates and returns a fibonacci function with memoization.
    
    
    Returns:
        function: A fibonacci function that uses caching
    """
    cache = {}

    def fibonacci(n):
        """
        Calculates the nth Fibonacci number using recursion with memoization.
        
        Args:
            n (int): The position in the Fibonacci sequence (0-indexed)
            
        Returns:
            int: The nth Fibonacci number
        """

        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]
    return fibonacci


if __name__ == "__main__":
    fibonacci = caching_fibonacci()

    print(fibonacci(10))
    print(fibonacci(15))