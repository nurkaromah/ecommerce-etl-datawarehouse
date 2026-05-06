TRUNCATE TABLE dim_product;
TRUNCATE TABLE dim_user;
TRUNCATE TABLE fact_order;

INSERT INTO dim_product(product_ID, product_name, category, brand)
SELECT DISTINCT
	product_ID,
	product_name,
	category,
	brand
FROM stg_products;

INSERT INTO dim_user(user_ID, username, email, gender, created_at)
SELECT DISTINCT
	user_ID,
	username,
	email,
	gender,
	created_at
FROM stg_users
WHERE flag_name = 'complete'
	AND flag_email = 'complete';

INSERT INTO fact_order(order_ID, user_key, product_key, price, quantity, total_amount, payment_method, payment_status, order_status, created_at)
WITH clean_stg_order AS (
	SELECT *
	FROM stg_orders
	WHERE flag_price IN ('normal', 'price discount 6')
	AND payment_status = 'paid'
	AND order_status != 'cancelled'
)
SELECT
	c.order_ID,
	u.user_key,
	p.product_key,
	c.price,
	c.quantity,
	c.total_amount,
	c.payment_method,
	c.payment_status,
	c.order_status,
	c.created_at
FROM clean_stg_order c
LEFT JOIN dim_user u ON c.user_ID = u.user_ID
LEFT JOIN dim_product p ON c.product_ID = p.product_ID
WHERE u.user_key IS NOT NULL;
