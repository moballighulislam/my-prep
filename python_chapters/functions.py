# def print_5_times(parameter,loop_amount):
#     while loop_amount <= 5:
#         print(loop_amount, parameter)
#         loop_amount += 1
#     return "done"


# response = print_5_times('mobi',0)
# print(response)


# def shouter(arg1,arg2):
#     counter = 0
#     if arg1 == 10:
#         print("you are too loud")
#         return
#     while counter <= arg1:
#         print(counter,arg2.upper())
#         counter += 1
#     return "done"


# defaultValue = shouter(5,"hello there")
# print(defaultValue)


def shouter(arg1,arg2):
    if arg1 <= 10:
        for i in range(arg1):
            print(arg2.upper())
    else:
        print("you are too loud")
    return "done"


default_value =shouter(10,"hello")
print(default_value)