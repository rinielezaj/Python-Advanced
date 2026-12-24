import pandas as pd
import numpy as np

df=pd.read_csv("avgIQpercountry.csv",index_col='Rank')
print(df.head()) #5 rreshtat e pare i shfaq
print(df['Country'])
print(df.info)
print(df[df['HDI (2021)'].isna()])
print("--------"*3)
print(df.sample(7))
print(df['Continent'].unique())

africa_df=df[df['Continent']=='Africa']
#africa_df.to_csv('./africa_country_details.csv')

#Read - Lexon
#To - Dergon

africa_df['Population - 2023']=africa_df['Population - 2023'].astype('float64')
print(africa_df['Population - 2023'].mean())

clever=df[df['Average IQ']>85]
#clever.to_csv('./clever.csv')
print(clever.groupby('Continent').size().sort_values(ascending=False))

print('Duplicates: ',df.duplicated().sum())

df.drop_duplicates(keep='first',inplace=True)
print(f"Duplicates after dropping: {df.duplicated().sum()}")

print(df[['Average IQ','Literacy Rate','Nobel Prices','Mean years of schooling - 2021','Population - 2023']].corr())