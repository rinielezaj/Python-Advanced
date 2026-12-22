import pandas as pd
import numpy as np
from typing import List

def numpy_oper():
    arr_2d:np.array=np.array([[2,4,6,8,10],[1,3,5,7,9],[5,1,2,3,4]])

    print(arr_2d.shape)
    print(arr_2d.shape)

    print(np.sum(arr_2d[1]))

def pandas_oper():
    products=['Apples','Mangoes','Grapes']
    revenues_in_euro=[100,150,500]

    sales_series=pd.Series(revenues_in_euro,index=products)
    print(sales_series['Grapes'])


def dataframes():
    data={'Name':['Person 1',"Person 2","Person 3","Person 4"],
          "Age":[30,35,45,None],
          "City":["Pristina","London","Berlin",None]}

    df=pd.DataFrame(data)
    print(df)


def read_csv_file():
    file_path='C:\\Users\\Student\\Downloads\\2026-quarter.csv'

    df=pd.read_csv(file=file_path)
    print(df['Series_title_1'])
    print(np.unique(df['Series_title_1']))

    print(df.columns)
    print(df.groupby('Series_title_1').size())

def main():
    # pandas_oper()
    dataframes()

if __name__=="__main__":
    main()