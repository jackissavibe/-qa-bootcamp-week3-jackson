-- RULE 1: Every order belongs to a customer that exists.
-- Find orders whose customer_id has no matching customer.

SELECT
    o.id AS order_id,
    o.customer_id
FROM orders o
LEFT JOIN customers c
    ON o.customer_id = c.id
WHERE c.id IS NULL;

-- RULE 2: No two customers share an email address.
-- Find all customer records involved in duplicate non-NULL email addresses.

SELECT
    c.id AS customer_id,
    c.name,
    c.email
FROM customers c
JOIN (
    SELECT email
    FROM customers
    WHERE email IS NOT NULL
    GROUP BY email
    HAVING COUNT(*) > 1
) duplicates
    ON c.email = duplicates.email
ORDER BY c.email, c.id;

-- RULE 3: Every order item has a quantity of at least 1.
-- Find order items with zero or negative quantities.

SELECT
    id AS order_item_id,
    order_id,
    product_id,
    quantity
FROM order_items
WHERE quantity < 1;


-- RULE 4: No product has negative stock.
-- Find products with stock below zero.

SELECT
    id AS product_id,
    name,
    stock
FROM products
WHERE stock < 0;


-- RULE 5: Every order has at least one item.
-- Find orders that have no matching order_items records.

SELECT
    o.id AS order_id,
    o.customer_id,
    o.status,
    o.total
FROM orders o
LEFT JOIN order_items oi
    ON o.id = oi.order_id
WHERE oi.id IS NULL;
