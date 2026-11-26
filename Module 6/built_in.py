import os #operating system
import json #javascript object notation
import datetime #ka te beje me daten dhe kohen
import re #regular expression
#paketa te gatshme prej python

print(os.path.isfile('./module1.py'))
for item in os.listdir('./'):
    if os.path.isfile(f'./{item}'):
        print(item)

print(datetime.date.isoweekday(datetime.date.today()))
#print(re.match('[a-zA-Z0-9]','Soteshtedite e marte!'))
print(re.search('[a-zA-Z0-9]', 'S oteshtedite e marte!').group())