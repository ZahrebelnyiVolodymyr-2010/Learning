from lesson_1.triangle_area_by_coordinates.task import run as task_2
from lesson_1.check_if_a_number_is_even_or_odd.task import run as task_3
from lesson_1.smallest_absolute_value.task import run as task_4

def select_a_task():
    while True:
        print("\n=== Lesson 1: Select a Task ===")
        print("2 - Triangle area by coordinates")
        print("3 - Check if a number is even or odd")
        print("4 - Smallest absolute value of three numbers")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "2":
            task_2()
        elif task == "3":
            task_3()
        elif task == "4":
            task_4()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")
