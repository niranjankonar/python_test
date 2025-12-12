import pandas as pd
import json


def my_fun():
    with open("json_data.json", 'r') as f:
        data = json.load(f)
    df = pd.json_normalize(data, record_path=['students'], meta=['school_name', 'location'])
    print(df)
    df1 = pd.read_csv('orders.csv', header=None)
    print(df1)
    print(df1.dtypes)
    print(df1.head(10))
    print(df1.head(10))
    print(df1.info())
    print(df1.describe())
    print(df1.columns)
    df1.columns = ['order_id', 'order_id', 'ship_date', 'ship_mode', 'customer_key',
                'region', 'product_id', 'category', 'sales', 'quantity', 'profit']
my_fun()












