import pandas as pd
import os
from database import engine
from products import product_data
from users import user_data
from orders import order_data

#engine = create_engine("mysql+mysqlconnector://root:@127.0.0.1/E_commerce_Data_Warehouse")

def run_all_raw():
	try:
		raw_products = product_data()
		raw_users = user_data()

		print("Generating products data...")
		df_products = pd.DataFrame(raw_products) if isinstance(raw_products, list) else raw_products

		print("Generating users data...")
		df_users = pd.DataFrame(raw_users) if isinstance(raw_products, list) else raw_users


		print("Generating orders data...")
		raw_orders = order_data(df_users, df_products)
		df_orders = pd.DataFrame(raw_orders) if isinstance(raw_orders, list) else raw_orders

		df_products.to_sql('products', con=engine, if_exists='replace', index=False)
		df_users.to_sql('users', con=engine, if_exists='replace', index=False)
		df_orders.to_sql('orders', con=engine, if_exists='replace', index=False)

		print("Uploaded succesfully")

	except Exception as e:
		print(f"Error Details: {e}")

if __name__ == "__main__":
	run_all_raw()
