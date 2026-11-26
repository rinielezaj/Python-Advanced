from emoji import emojize, LANGUAGES
import pandas

print(emojize('Python is :thumbs_up: , :snake: , :red_heart: , :laughing:',variant="emoji_type"))
print(emojize(':pulgar_hacia_arriba:',language='es'))

# Constants are called with capital letters when being called as variables

df=pandas.DataFrame({'name':['Ernes','Edlira','Rini','Olti'],'age':[17,15,16,17,18],'gender':['M','F','M',pandas.NA]})

print(df['name'][2])