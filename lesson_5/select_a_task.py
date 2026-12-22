from lesson_5.fill_2d_array_with_indices.task import run as task_1
from lesson_5.check_non_increasing_order.task import run as task_2
from lesson_5.transpose_square_matrix.task import run as task_3
from lesson_5.remove_kth_element.task import run as task_4

def select_a_task():
    while True:
        print("\n=== Lesson 5: Select a Task ===")
        print("1 - Fill 2D array with index values (alternating signs)")
        print("2 - Check if array is sorted in non-increasing order")
        print("3 - Transpose NxN 2D array")
        print("4 - Delete k-th element with left shift")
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
