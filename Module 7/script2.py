from xmlrpc.client import Error

nr=int("42")
print(type(nr))

print(str(False))
print(bool(21))

#z=int("a3b9c") nuk funksionon
print(type(float('52.5')))

name=input("Enter your name:\n")
age=int(input(f"Please enter your age Mr.Ms. {name}:\n"))

try:
    print(50/0)
except ZeroDivisionError as e:
    print('Ka ndodhur nje gabim gjate ekzekutimit')


try:
    with open('./xyz.py') as o:
        result=o.readlines()
        print(result)
except FileNotFoundError as e:
    print('File not found')
finally:
    o.close()
