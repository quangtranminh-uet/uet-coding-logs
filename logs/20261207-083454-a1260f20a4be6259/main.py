def uses_only(word: str, available: str) -> bool:
    word_lower = word.lower()
    available_lower = available.lower()
    for ch in word_lower:
        if ch not in available_lower:
            return False
    return True

def uses_all(word: str, required: str) -> bool:
    word_lower = word.lower()
    required_lower = required.lower()
    for ch in required_lower:
        if ch not in word_lower:
            return False
    return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))