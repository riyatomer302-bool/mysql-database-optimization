import random

def generate_seed_file(filename="seed_data.sql", num_customers=1000, num_products=100, num_orders=5000):
    categories = ['Electronics', 'Apparel', 'Home', 'Books', 'Beauty']
    
    with open(filename, 'w') as f:
        f.write("USE ecommerce_analytics;\n SET FOREIGN_KEY_CHECKS = 0;\n TRUNCATE order_items;\n TRUNCATE orders;\n TRUNCATE products;\n TRUNCATE customers;\n SET FOREIGN_KEY_CHECKS = 1;\n")
        
        # Customers
        f.write("\n-- Seeding Customers\nINSERT INTO customers (first_name, last_name, email) VALUES \n")
        cust_lines = [f"('User{i}', 'Test{i}', 'user{i}@example.com')" for i in range(1, num_customers + 1)]
        f.write(",\n".join(cust_lines) + ";\n")
        
        # Products
        f.write("\n-- Seeding Products\nINSERT INTO products (product_name, category, price, stock_quantity) VALUES \n")
        prod_lines = [f"('Product {i}', '{random.choice(categories)}', {round(random.uniform(5.0, 500.0), 2)}, {random.randint(10, 500)})" for i in range(1, num_products + 1)]
        f.write(",\n".join(prod_lines) + ";\n")
        
        # Orders and Order Items
        f.write("\n-- Seeding Orders and Items\n")
        for order_id in range(1, num_orders + 1):
            cust_id = random.randint(1, num_customers)
            f.write(f"INSERT INTO orders (customer_id, order_date, total_amount) VALUES ({cust_id}, DATE_SUB(NOW(), INTERVAL {random.randint(0, 365)} DAY), 0.00);\n")
            
            # 1 to 3 items per order
            num_items = random.randint(1, 3)
            for _ in range(num_items):
                prod_id = random.randint(1, num_products)
                qty = random.randint(1, 4)
                f.write(f"INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES ({order_id}, {prod_id}, {qty}, (SELECT price FROM products WHERE product_id = {prod_id}));\n")
        
        # Update order totals based on items
        f.write("\n-- Update Order Totals\nUPDATE orders o SET total_amount = (SELECT SUM(quantity * unit_price) FROM order_items WHERE order_id = o.order_id);\n")

if __name__ == "__main__":
    print("Generating large scale seed_data.sql dataset...")
    generate_seed_file()
    print("Done! Import seed_data.sql into MySQL database.")