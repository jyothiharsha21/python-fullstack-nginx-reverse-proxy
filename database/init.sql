CREATE DATABASE employee_db;

USE employee_db;

CREATE TABLE employees(

id INT AUTO_INCREMENT PRIMARY KEY,

name VARCHAR(100),

email VARCHAR(100)

);

INSERT INTO employees(name,email)
VALUES
("Harsha","harsha@gmail.com"),
("Mustafa","mustafa@gmail.com");
