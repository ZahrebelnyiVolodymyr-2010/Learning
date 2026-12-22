from lesson_4.arithmetic_and_geometric_mean.task import run as task_1
from lesson_4.prime_numbers_in_array.task import run as task_2
from lesson_4.composite_numbers_count.task import run as task_3
from lesson_4.replace_evens_with_zeros.task import run as task_4

def select_a_task():
    while True:
        print("\n=== Lesson 4: Select a Task ===")
        print("1 - Arithmetic and geometric mean (400 elements)")
        print("2 - Prime numbers in array (1000 elements)")
        print("3 - Composite numbers count (1000 elements)")
        print("4 - Replace even numbers with zeros (2000 elements)")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "1":
            task_1()
        elif task == "2":
            task_2()
        elif task == "3":
            task_3()
        elif task == "4":
            task_4()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")
