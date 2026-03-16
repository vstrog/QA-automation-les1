#!/usr/bin/env python

def calc_geometry():
    radius: int = 7
    pi: float = 3.14159
    rect_height: int = 10
    rect_width: int = 20

    #math
    circle_area: float = pi * (radius **2)
    rect_area: int = rect_height * rect_width
    total_area: float = rect_area + circle_area

    print(f"------Results of calculation:------")
    print(f"Circle area: { circle_area:.2f}")
    print(f"Rectangle area: { rect_area }")
    print(f"Total area: { total_area:.2f}")

calc_geometry()