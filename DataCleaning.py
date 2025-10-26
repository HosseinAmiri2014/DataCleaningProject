import pandas as pd
import numpy as np



#Qestion No.1

customer_data = pd.read_csv("customerinfo.csv")
transaction_data = pd.read_csv("transaction.csv")

print(customer_data.columns)
print(transaction_data.columns)

#Qestion No.2


cols=['first_name', 'last_name', 'gender', 'email',
       'phone_number', 'address', 'city', 'country']


duplicate_customers=customer_data.duplicated(subset=cols, keep=False)
duplicate_recs=customer_data[duplicate_customers]
sorted_duplicated_recs=duplicate_recs.sort_values(by=['customer_id','last_name'])
print(sorted_duplicated_recs)

customer_data.drop_duplicates(subset=cols, keep='first', inplace=True)
print(customer_data.shape)

#Qestion No.3

missing_values=customer_data.isnull().sum()
print(missing_values[missing_values > 0])
print(transaction_data[transaction_data.isna().any(axis=1)].shape[0])


#Qestion No.4&5

transaction_data['total_amount']=pd.to_numeric(transaction_data['total_amount'], errors='coerce')
transaction_data.fillna(value={'quantity':transaction_data['quantity'].mode()[0],
                              'product_name':transaction_data['product_name'].mode()[0],
                              'date':transaction_data['date'].mode()[0],
                              'total_amount':transaction_data['total_amount'].mean(),
                              'unit_price':transaction_data['unit_price'].mean()}, inplace=True)

print(transaction_data.shape)

transaction_data[transaction_data.isna().any(axis=1)].shape[0]
transaction_data=transaction_data.dropna(subset=['date', 'total_amount'])
print(transaction_data)
#Qestion No.6&7


merged_data=pd.merge(customer_data,transaction_data, on='customer_id')
merged_data.to_csv('merged_data.csv', index=False)

print(pd.read_csv('merged_data.csv'))
