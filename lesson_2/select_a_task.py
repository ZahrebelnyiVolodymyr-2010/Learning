from lesson_2.palindrome_check.task import run as task_1
from lesson_2.word_count.task import run as task_2
from lesson_2.guess_the_number.task import run as task_3

def select_a_task():
    while True:
        print("\n=== Lesson 2: Select a Task ===")
        print("1 - Remove spaces and check for palindrome")
        print("2 - Count words in a string")
        print("3 - 'Guess the Number' game")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "1":
            task_1()
        elif task == "2":
            task_2()
        elif task == "3":
            task_3()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")
