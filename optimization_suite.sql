USE ecommerce_analytics;

-- =========================================================================
-- CASE STUDY: Slow Analytical Query vs Optimized Version
-- Objective: Find total spending and favorite product category per customer
-- =========================================================================

-- [BEFORE OPTIMIZATION] Unindexed Analysis
-- This causes full table scans across large datasets during table joins.
EXPLAIN ANALYZE
SELECT c.customer_id, c.email, p.category, SUM(oi.quantity * oi.unit_price) as total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
GROUP BY c.customer_id, p.category
ORDER BY total_spent DESC;


-- [THE OPTIMIZATION STEP] Applying Strategic Composite Indexes
-- Speeds up Foreign Key resolution and eliminates temporary sorting tables.
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_order_items_composite ON order_items(order_id, product_id);
CREATE INDEX idx_products_category ON products(category);


-- [AFTER OPTIMIZATION] Indexed Analysis
-- Re-run to see index lookups replacing full-table scans.
EXPLAIN ANALYZE
SELECT c.customer_id, c.email, p.category, SUM(oi.quantity * oi.unit_price) as total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
GROUP BY c.customer_id, p.category
ORDER BY total_spent DESC;