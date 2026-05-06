# BRAND
CREATE TABLE brand (
    brand_id    SERIAL PRIMARY KEY,
    brand_name  VARCHAR(100) NOT NULL,
    country     VARCHAR(50),
    created_at  TIMESTAMP DEFAULT NOW()
);
 
# CATEGORY
CREATE TABLE category (
    category_id        SERIAL PRIMARY KEY,
    category_name      VARCHAR(100) NOT NULL,
    parent_category_id INT REFERENCES category(category_id),
    level              SMALLINT NOT NULL CHECK (level IN (1, 2)),
    created_at         TIMESTAMP DEFAULT NOW()
);
 
# SELLER
CREATE TABLE seller (
    seller_id   SERIAL PRIMARY KEY,
    seller_name VARCHAR(150) NOT NULL,
    join_date   DATE,
    seller_type VARCHAR(50) CHECK (seller_type IN ('Official', 'Marketplace')),
    rating      DECIMAL(2,1) CHECK (rating BETWEEN 0 AND 5),
    country     VARCHAR(50) DEFAULT 'Vietnam'
);
 
# PRODUCT
CREATE TABLE product (
    product_id     SERIAL PRIMARY KEY,
    product_name   VARCHAR(200) NOT NULL,
    category_id    INT REFERENCES category(category_id),
    brand_id       INT REFERENCES brand(brand_id),
    seller_id      INT REFERENCES seller(seller_id),
    price          DECIMAL(12,2) NOT NULL,
    discount_price DECIMAL(12,2),
    stock_qty      INT DEFAULT 0,
    rating         FLOAT CHECK (rating BETWEEN 0 AND 5),
    created_at     TIMESTAMP DEFAULT NOW(),
    is_active      BOOLEAN DEFAULT TRUE,
    CONSTRAINT chk_discount CHECK (discount_price <= price)
);
 
# ORDER
CREATE TABLE "order" (
    order_id     SERIAL PRIMARY KEY,
    order_date   TIMESTAMP NOT NULL,
    seller_id    INT REFERENCES seller(seller_id),
    status       VARCHAR(20) CHECK (status IN ('PLACED','PAID','SHIPPED','DELIVERED','CANCELLED','RETURNED')),
    total_amount DECIMAL(12,2),
    created_at   TIMESTAMP DEFAULT NOW()
);
 
# ORDER_ITEM
CREATE TABLE order_item (
    order_item_id SERIAL PRIMARY KEY,
    order_id      INT REFERENCES "order"(order_id),
    product_id    INT REFERENCES product(product_id),
    quantity      INT NOT NULL CHECK (quantity > 0),
    unit_price    DECIMAL(12,2) NOT NULL,
    subtotal      DECIMAL(12,2) GENERATED ALWAYS AS (quantity * unit_price) STORED
);
 
# PROMOTION
CREATE TABLE promotion (
    promotion_id   SERIAL PRIMARY KEY,
    promotion_name VARCHAR(100) NOT NULL,
    promotion_type VARCHAR(50) CHECK (promotion_type IN ('product','category','seller','flash_sale')),
    discount_type  VARCHAR(20) CHECK (discount_type IN ('percentage','fixed_amount')),
    discount_value NUMERIC(10,2) NOT NULL,
    start_date     DATE NOT NULL,
    end_date       DATE NOT NULL,
    CONSTRAINT chk_dates CHECK (end_date > start_date)
);
 
# PROMOTION_PRODUCT
CREATE TABLE promotion_product (
    promo_product_id SERIAL PRIMARY KEY,
    promotion_id     INT REFERENCES promotion(promotion_id),
    product_id       INT REFERENCES product(product_id),
    created_at       TIMESTAMP DEFAULT NOW(),
    UNIQUE (promotion_id, product_id)
);
 