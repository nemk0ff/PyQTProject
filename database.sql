CREATE DATABASE IF NOT EXISTS flower_shop;
USE flower_shop;

-- Таблица пользователей
CREATE TABLE users
(
    id        INT PRIMARY KEY AUTO_INCREMENT,
    username  VARCHAR(50) UNIQUE               NOT NULL,
    password  VARCHAR(50)                      NOT NULL,
    role      ENUM('admin', 'user', 'manager') NOT NULL,
    full_name VARCHAR(100)
);

-- Таблица клиентов
CREATE TABLE clients
(
    id        INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    phone     VARCHAR(20),
    email     VARCHAR(100)
);

-- Таблица цветов
CREATE TABLE flowers
(
    id       INT PRIMARY KEY AUTO_INCREMENT,
    name     VARCHAR(50)    NOT NULL,
    color    VARCHAR(30),
    type     VARCHAR(50),
    price    DECIMAL(10, 2) NOT NULL,
    occasion VARCHAR(50),
    quantity INT DEFAULT 0
);

-- Таблица букетов
CREATE TABLE bouquets
(
    id       INT PRIMARY KEY AUTO_INCREMENT,
    name     VARCHAR(100)   NOT NULL,
    price    DECIMAL(10, 2) NOT NULL,
    occasion VARCHAR(50)
);

-- Таблица заказов
CREATE TABLE orders
(
    id          INT PRIMARY KEY AUTO_INCREMENT,
    client_id   INT,
    flower_id   INT,
    bouquet_id  INT,
    quantity    INT NOT NULL,
    total_price DECIMAL(10, 2),
    status      VARCHAR(20) DEFAULT 'Новый',
    order_date  TIMESTAMP   DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (client_id) REFERENCES clients (id),
    FOREIGN KEY (flower_id) REFERENCES flowers (id),
    FOREIGN KEY (bouquet_id) REFERENCES bouquets (id)
);

-- Заполняем тестовыми данными
INSERT INTO users (username, password, role, full_name)
VALUES ('admin', 'admin123', 'admin', 'Администратор'),
       ('user', 'user123', 'user', 'Продавец Флорист'),
       ('manager', 'manager123', 'manager', 'Менеджер по закупкам');

INSERT INTO clients (full_name, phone, email)
VALUES ('Иванов Иван', '+79991234567', 'ivan@mail.ru'),
       ('Петрова Мария', '+79997654321', 'petrova@mail.ru');

INSERT INTO flowers (name, color, type, price, occasion, quantity)
VALUES ('Роза', 'Красная', 'Розы', 150.00, 'Любовь', 25),
       ('Тюльпан', 'Желтый', 'Луковичные', 80.00, 'Весна', 40),
       ('Ромашка', 'Белая', 'Полевые', 50.00, 'Дружба', 30);

INSERT INTO bouquets (name, price, occasion)
VALUES ('Любовь и страсть', 1200.00, 'Любовь'),
       ('Весенний букет', 800.00, 'Весна'),
       ('Полевая радость', 500.00, 'Дружба');

INSERT INTO orders (client_id, flower_id, bouquet_id, quantity, total_price, status)
VALUES (1, 1, NULL, 5, 750.00, 'Готов'),
       (2, NULL, 2, 1, 800.00, 'Новый');