def reverse_string(text: str) -> str:
    """Reverses the characters in a string safely."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    return text[::-1]

def count_words(sentence: str) -> int:
    """Counts words in a sentence safely."""
    if not sentence:
        return 0
    return len(sentence.split())

def celsius_to_fahrenheit(celsius: float) -> float:
    """Converts Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32

def factorial(n: int) -> int:
    """Returns factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
