import os
from typing import List

file_path='./example1.txt'
if os.path.isfile(file_path):
    file=open(file=file_path,mode='r')

    content=file.read()
    print(content)
    file.close()
else:
    file=open(file_path,'x')
    file.write("We created a file")
    file.close()


with open('./example.txt','r') as f:
    print(f.readline())

with open("./example.txt",'a') as a:
    a.write('\nAppend a piece of text!\n')

with open(file_path,'w') as write_oper:
    write_oper.write("11Test file1111\n")

lines:List[str]=['First Line\n','Second Line\n','Below we append new text\n']

with open("new_file.txt",'w+') as new:
    content=open("./example.txt",'r').readlines()
    for line in content:
        lines.append(line)
    new.writelines(lines)