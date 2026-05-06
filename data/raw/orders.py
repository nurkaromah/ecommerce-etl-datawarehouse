import pandas as pd
import random
from users import user_data
from products import product_data
from datetime import datetime, timedelta
from database import engine



df_users = user_data()
df_products = product_data()

def order_data(df_users, df_products):

	if isinstance(df_users, list):
		df_users = pd.DataFrame(df_users)

	if isinstance(df_products, list):
		df_products = pd.DataFrame(df_products)

	payment_method = ["Transfer Bank", "QRIS", "E-Wallet", "Credit Card", "COD"]
	payment_status = ["Paid", "Unpaid"]
	order_status = ["Pending", "Processing", "Shipped", "Delivered", "Cancelled", "Return"]

	data = []

	for i in range(250):
		random_user = df_users.sample(n=1).iloc[0]
		user_id = random_user["user_ID"]
		user_name = random_user["user_name"]

		random_product = df_products.sample(n=1).iloc[0]
		product_id = random_product["product_ID"]
		product_name = random_product["product_name"]
		price = random_product["price"]
		if random.random() < 0.05:
			price = price * 1.5
		elif random.random() < 0.1:
			price = 0
		elif random.random() < 0.3:
			price = price - 6

		quantity = random.randint(1, 3)
		total_amount = price * quantity

		p_method = random.choice(payment_method)
		p_status = random.choice(payment_status)
		o_status = random.choice(order_status)

		random_days = random.randrange((datetime(2026, 4, 19) - datetime(2018, 8, 30)).days)
		random_hours = random.randint(0, 23)
		random_minutes = random.randint(0, 59)
		random_seconds = random.randint(0, 59)
		random_date = (datetime(2018, 8, 30) + timedelta(days=random_days, hours=random_hours, minutes=random_minutes, seconds=random_seconds)).strftime("%Y-%m-%d %H-%M-%S")

		data.append({
			"order_ID": i + 1,
			"user_ID": user_id,
			"user_name": user_name,
			"product_ID": product_id,
			"product_name": product_name,
			"price": price,
			"quantity": quantity,
			"total_amount": total_amount,
			"payment_method": p_method,
			"payment_status": p_status,
			"order_status": o_status,
			"created_at": random_date
		})

	df_orders = pd.DataFrame(data)
	return df_orders


