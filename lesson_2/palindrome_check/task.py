from lesson_2.palindrome_check.calculations import is_palindrome

def run():
    print("\n--- Lesson 2, Task 1: Palindrome Check ---")
    raw_text = input("Enter a string: ")
    if is_palindrome(raw_text):
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")
