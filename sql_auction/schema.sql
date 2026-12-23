CREATE TABLE users (
    user_id BIGINT PRIMARY KEY,
    created_at TIMESTAMP NOT NULL,
    region_code VARCHAR(16)
);

CREATE TABLE items (
    item_id BIGINT PRIMARY KEY,
    seller_id BIGINT NOT NULL REFERENCES users(user_id),
    category VARCHAR(64) NOT NULL,
    status VARCHAR(24) NOT NULL
);

CREATE TABLE bids (
    bid_id BIGINT PRIMARY KEY,
    item_id BIGINT NOT NULL REFERENCES items(item_id),
    bidder_id BIGINT NOT NULL REFERENCES users(user_id),
    bid_amount DECIMAL(12, 2) NOT NULL,
    bid_time TIMESTAMP NOT NULL
);

CREATE TABLE orders (
    order_id BIGINT PRIMARY KEY,
    item_id BIGINT NOT NULL REFERENCES items(item_id),
    buyer_id BIGINT NOT NULL REFERENCES users(user_id),
    final_price DECIMAL(12, 2) NOT NULL,
    created_at TIMESTAMP NOT NULL
);

CREATE TABLE payments (
    payment_id BIGINT PRIMARY KEY,
    order_id BIGINT NOT NULL REFERENCES orders(order_id),
    amount DECIMAL(12, 2) NOT NULL,
    status VARCHAR(24) NOT NULL,
    paid_at TIMESTAMP
);
