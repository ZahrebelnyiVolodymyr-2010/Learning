from lesson_1.select_a_task import select_a_task as lesson_1_menu
from lesson_2.select_a_task import select_a_task as lesson_2_menu
from lesson_4.select_a_task import select_a_task as lesson_4_menu
from lesson_5.select_a_task import select_a_task as lesson_5_menu

def main_menu():
    while True:
        print("\n==============================")
        print("Select a lesson:")
        print("1 - Lesson 1 (Methods and Basic Algorithms)")
        print("2 - Lesson 2 (Strings and Loops)")
        print("4 - Lesson 4 (Array Module)")
        print("5 - Lesson 5 (2D Arrays and Array Operations)")
        print("0 - Exit")

        lesson = input("Enter lesson number: ").strip()

        if lesson == "1":
            lesson_1_menu()
        elif lesson == "2":
            lesson_2_menu()
        elif lesson == "4":
            lesson_4_menu()
        elif lesson == "5":
            lesson_5_menu()
        elif lesson == "0":
            print("Program finished.")
            break
        else:
            print("Invalid lesson number. Please try again.")
