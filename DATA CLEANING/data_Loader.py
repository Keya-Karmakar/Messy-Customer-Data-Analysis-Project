import pandas as p 
from pathlib import Path
# data=p.read_csv("Keya_Project\DATA\RAW_DATA\messy_customer_sales_data.csv")
# print(data.head())

# print("Data Information..................................")
# print(data)



def load_csv():
    project_root=Path(__file__).parent.parent
    file_path=project_root/"DATA"/"RAW_DATA"/"messy_customer_sales_data.csv"
    df=p.read_csv(file_path)
    #print(df)
    return df