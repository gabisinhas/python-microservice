CREATE ROLE checkout_user WITH LOGIN PASSWORD 'checkout_password';
GRANT ALL PRIVILEGES ON DATABASE checkout_db TO checkout_user;