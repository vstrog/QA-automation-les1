#!/usr/bin/env python

def var_print():
    my_age = 33
    my_salary = 3800
    my_address = "Beer_Sheva"
    my_name = "Viqtor"
    my_height = 177

    print(f" { my_name = } and { my_salary = } and { my_age = } and { my_height = } and { my_address = }")

var_print()


def var_print2(my_age : int, my_salary : int, my_height : int, my_address : str, my_name : str) -> None:
    print("----Data about me in 2030:----")
    print(f"{ my_name = }")
    print(f"{ my_salary = }")
    print(f"{ my_age = }")
    print(f"{ my_height = }")
    print(f"{ my_address = }")

var_print2(
    my_age = 36,
    my_salary = 25000,
    my_height = 177,
    my_address = "Netanya",
    my_name = "Viqtor",
)