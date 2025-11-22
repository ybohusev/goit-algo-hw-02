from collections import deque

def is_palindrome(s: str) -> bool:
    d = deque(s.lower())
    
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True



if __name__ == "__main__":
    test_strings = ["radar", "hello", "LEVeL", "WORld", "appa", "tera"]
    for s in test_strings:
        result = is_palindrome(s)
        print(f"Is '{s}' a palindrome? {result}")