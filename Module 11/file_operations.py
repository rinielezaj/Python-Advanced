import os
from typing import List

from pandas.io.common import stringify_path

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


def seek_for_line(char_index,fp)->None:
    with open(fp,'r') as file_r:
        file_r.seek(char_index) #shift te line i caktuar
        print(file_r.readline()) #vetem e lexon rreshtin


def write_binary(data)->None:
    with open("test1.bin",'wb+') as bin_file:
        bin_file.write(data)

def read_binary()->None:
    with open("test1.bin",'rb') as bin_file:
        print(bin_file.read())


def string_operations1():
    #replace, split, strip
    with open("new_file.txt",'r+') as string:
        content=string.read()
        content=content.replace('Line','Linje')
        content = content.replace(' ','')
        content = content.replace('\n','')
        print(content)

def string_operations2():
    s="  xyz "
    print(len(s))
    print(len(s.strip()))
    with open("new_file.txt",'r+') as string:
        content = string.read()
        content=content.split()
        for word in content:
            print(word)

def main()->None:
    seek_for_line(25,'./example.txt')

    binary_data=b'This is some binary dataH'
    write_binary(binary_data)
    read_binary()
    string_operations1()
    string_operations2()

if __name__=="__main__":
    main()