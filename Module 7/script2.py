# nr=int("42")
# print(type(nr))
#
# print(str(False))
# print(bool(21))
#
# #z=int("a3b9c") nuk funksionon
# print(type(float('52.5')))
#
# name=input("Enter your name:\n")
# age=int(input(f"Please enter your age Mr.Ms. {name}:\n"))
#
# try:
#     print(50/0)
# except ZeroDivisionError as e:
#     print('Ka ndodhur nje gabim gjate ekzekutimit')
#
#
# #try:
#     with open('./xyz.py') as o:
#         result=o.readlines()
#         print(result)
# except FileNotFoundError as e:
#     print('File not found')
# finally:
#     o.close()
#
# try:
#     print(50/0)
# except PermissionError | ZeroDivisionError as e:
#     print('Ka ndodhur nje gabim gjate ekzekutimit')
# else:
#     print('Pjesa tjeter')
# finally:
#     print('A do te ekzekutohet kjo pjese')

def safe_divide(a,b):
    try:
        return a/b
    except ArithmeticError as e:
        print(f"Math error occured: {e}")
        return None
safe_divide(10,2)

print(safe_divide(10,2))