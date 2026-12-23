-- 1. Multi-table join: orders with buyer, item category, and payment status
SELECT o.order_id, u.region_code, i.category, o.final_price, p.status AS payment_status
FROM orders o
JOIN users u ON o.buyer_id = u.user_id
JOIN items i ON o.item_id = i.item_id
LEFT JOIN payments p ON o.order_id = p.order_id;

-- 2. Cumulative spend (LTV) per buyer on settled payments
SELECT buyer_id, SUM(p.amount) AS total_paid_amount, COUNT(DISTINCT o.order_id) AS paid_orders
FROM orders o
JOIN payments p ON o.order_id = p.order_id
WHERE p.status = 'PAID'
GROUP BY buyer_id;

-- 3. Latest transaction per user using ROW_NUMBER()
WITH ranked_orders AS (
    SELECT o.*, ROW_NUMBER() OVER (PARTITION BY buyer_id ORDER BY created_at DESC, order_id DESC) AS rn
    FROM orders o
)
SELECT order_id, buyer_id, final_price, created_at
FROM ranked_orders
WHERE rn = 1;

-- 4. Running GMV by category and day using SUM() OVER()
WITH daily_gmv AS (
    SELECT i.category, DATE(o.created_at) AS dt, SUM(o.final_price) AS gmv
    FROM orders o
    JOIN items i ON o.item_id = i.item_id
    GROUP BY i.category, DATE(o.created_at)
)
SELECT category, dt, gmv, SUM(gmv) OVER (PARTITION BY category ORDER BY dt) AS cumulative_gmv
FROM daily_gmv;

-- 5. Bid-to-order conversion CTE by category
WITH bid_users AS (
    SELECT i.category, COUNT(DISTINCT b.bidder_id) AS bidders
    FROM bids b JOIN items i ON b.item_id = i.item_id GROUP BY i.category
),
order_users AS (
    SELECT i.category, COUNT(DISTINCT o.buyer_id) AS buyers
    FROM orders o JOIN items i ON o.item_id = i.item_id GROUP BY i.category
)
SELECT bu.category, bu.bidders, COALESCE(ou.buyers, 0) AS buyers,
       ROUND(COALESCE(ou.buyers, 0) * 1.0 / NULLIF(bu.bidders, 0), 4) AS bid_to_buyer_rate
FROM bid_users bu LEFT JOIN order_users ou ON bu.category = ou.category;

-- 6. Unpaid or failed settlement check
SELECT o.order_id, o.buyer_id, o.final_price, COALESCE(p.status, 'MISSING') AS payment_status
FROM orders o
LEFT JOIN payments p ON o.order_id = p.order_id
WHERE p.order_id IS NULL OR p.status <> 'PAID';

-- Optional transaction pattern (adapt placeholder syntax to driver):
-- BEGIN;
-- UPDATE items SET status = 'SOLD' WHERE item_id = :item_id AND status = 'ACTIVE';
-- INSERT INTO orders (...) VALUES (...);
-- INSERT INTO payments (...) VALUES (...);
-- COMMIT;
