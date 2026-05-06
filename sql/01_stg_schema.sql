-- Create staging table for products
CREATE TABLE IF NOT EXISTS stg_products(
	product_ID INT AUTO_INCREMENT PRIMARY KEY,
	product_name VARCHAR(255),
	category VARCHAR(255),
	brand VARCHAR(255),
	price DECIMAL(12, 2)
);

-- Create staging table for user
CREATE TABLE IF NOT EXISTS  stg_users(
	user_ID INT AUTO_INCREMENT PRIMARY KEY,
	username VARCHAR(255),
	flag_name VARCHAR(255),
	email VARCHAR(255),
	flag_email VARCHAR(255),
	gender VARCHAR(255),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create staging table for products
CREATE TABLE IF NOT EXISTS stg_orders(
	order_ID INT AUTO_INCREMENT PRIMARY KEY,
	user_ID INT,
	product_ID INT,
	product_name VARCHAR(255),
	price DECIMAL(12, 2),
	flag_price VARCHAR(255),
	quantity INT,
	total_amount DECIMAL(12, 2),
	payment_method VARCHAR(255),
	payment_status VARCHAR(255),
	order_status VARCHAR(255),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
