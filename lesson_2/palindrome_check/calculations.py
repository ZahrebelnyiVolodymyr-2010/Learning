def remove_spaces(text: str) -> str:
    return text.replace(" ", "")

def is_palindrome(raw_text: str) -> bool:
    no_spaces = remove_spaces(raw_text)
    letters_only = "".join(ch for ch in no_spaces if ch.isalpha()).lower()
    return bool(letters_only) and letters_only == letters_only[::-1]
