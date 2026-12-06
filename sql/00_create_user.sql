-- 00_create_user.sql : run ONCE as SYSTEM in SQL Developer (connection: SYSTEM @ localhost:1521/XEPDB1)
-- Creates a separate user for the project. Change the password.
CREATE USER project_user IDENTIFIED BY "YourPassword"
  DEFAULT TABLESPACE users QUOTA UNLIMITED ON users;
GRANT CREATE SESSION, CREATE TABLE, CREATE VIEW, CREATE PROCEDURE TO project_user;
