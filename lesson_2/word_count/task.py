from lesson_2.word_count.calculations import count_words

def run():
    print("\n--- Lesson 2, Task 2: Word Count ---")
    text = input("Enter a string of words separated by spaces: ")
    print(f"Number of words in the string: {count_words(text)}")
