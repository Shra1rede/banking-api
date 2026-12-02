CREATE DATABASE IF NOT EXISTS banking_db;
USE banking_db;
CREATE TABLE IF NOT EXISTS customer (customer_id INT PRIMARY KEY, customer_name VARCHAR(100) NOT NULL, email VARCHAR(150) NOT NULL, status VARCHAR(20) NOT NULL);
CREATE TABLE IF NOT EXISTS loan (loan_id INT PRIMARY KEY, customer_id INT NOT NULL, loan_type VARCHAR(30) NOT NULL, loan_amount DECIMAL(12,2) NOT NULL, outstanding_balance DECIMAL(12,2) NOT NULL, FOREIGN KEY(customer_id) REFERENCES customer(customer_id));
CREATE TABLE IF NOT EXISTS payment (payment_id INT PRIMARY KEY, loan_id INT NOT NULL, next_due_date DATE NOT NULL, payment_amount DECIMAL(12,2) NOT NULL, payment_status VARCHAR(20) NOT NULL, FOREIGN KEY(loan_id) REFERENCES loan(loan_id));
