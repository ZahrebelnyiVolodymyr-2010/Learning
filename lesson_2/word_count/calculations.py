import string

def count_words(text: str) -> int:
    words = [
        word for word in (token.strip(string.punctuation) for token in text.split())
        if any(ch.isalpha() for ch in word)
    ]
    return len(words)
