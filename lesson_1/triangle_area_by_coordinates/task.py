from app.utils import get_float_input
from lesson_1.triangle_area_by_coordinates.calculations import calculate_triangle_area

def run():
    print("\n--- Lesson 1, Task 2: Triangle Area ---")
    print("Enter the coordinates of the triangle's vertices:")
    x1 = get_float_input("x1: ")
    y1 = get_float_input("y1: ")
    x2 = get_float_input("x2: ")
    y2 = get_float_input("y2: ")
    x3 = get_float_input("x3: ")
    y3 = get_float_input("y3: ")

    area = calculate_triangle_area(x1, y1, x2, y2, x3, y3)
    if area == 0:
        print("The points are collinear; such a triangle does not exist (area = 0).")
    else:
        print(f"The area of the triangle is: {area:.2f}")
