-- CSDB1102 Book Store Management System - full script (Oracle)

-- ===== 01_create =====
CREATE TABLE PUBLISHER (
  Publisher_ID    NUMBER(5)     PRIMARY KEY,
  Publisher_Name  VARCHAR2(60)  NOT NULL,
  Country         VARCHAR2(30)  NOT NULL,
  Phone           VARCHAR2(15)  UNIQUE
);

CREATE TABLE CUSTOMER (
  Customer_ID    NUMBER(6)     PRIMARY KEY,
  Customer_Name  VARCHAR2(60)  NOT NULL,
  Phone          VARCHAR2(15)  NOT NULL,
  Email          VARCHAR2(60)  UNIQUE,
  City           VARCHAR2(30)
);

CREATE TABLE BOOK (
  Book_ID       NUMBER(6)     PRIMARY KEY,
  ISBN          VARCHAR2(17)  NOT NULL UNIQUE,
  Title         VARCHAR2(100) NOT NULL,
  Author        VARCHAR2(60)  NOT NULL,
  Price         NUMBER(6,2)   NOT NULL CHECK (Price > 0),
  Publish_Year  NUMBER(4),
  Book_Type     VARCHAR2(10)  NOT NULL
                CHECK (Book_Type IN ('PRINTED','EBOOK')),
  Publisher_ID  NUMBER(5)     NOT NULL
                REFERENCES PUBLISHER(Publisher_ID)
);

CREATE TABLE PRINTED_BOOK (
  Book_ID       NUMBER(6)     PRIMARY KEY
                REFERENCES BOOK(Book_ID) ON DELETE CASCADE,
  No_Of_Pages   NUMBER(5)     NOT NULL,
  Cover_Type    VARCHAR2(15)  DEFAULT 'Paperback'
);

CREATE TABLE EBOOK (
  Book_ID       NUMBER(6)     PRIMARY KEY
                REFERENCES BOOK(Book_ID) ON DELETE CASCADE,
  File_Size_MB  NUMBER(6,1)   NOT NULL,
  File_Format   VARCHAR2(10)  CHECK (File_Format IN ('PDF','EPUB','MOBI'))
);

CREATE TABLE PURCHASE (
  Purchase_ID    NUMBER(8)    PRIMARY KEY,
  Customer_ID    NUMBER(6)    NOT NULL REFERENCES CUSTOMER(Customer_ID),
  Book_ID        NUMBER(6)    NOT NULL REFERENCES BOOK(Book_ID),
  Purchase_Date  DATE         NOT NULL,
  Quantity       NUMBER(3)    NOT NULL CHECK (Quantity > 0),
  Total_Amount   NUMBER(8,2)  NOT NULL
);

-- ===== 02a_insert_publisher_customer =====
INSERT INTO PUBLISHER VALUES (1, 'Dar Al-Shorouk', 'Egypt', '22345001');
INSERT INTO PUBLISHER VALUES (2, 'Oxford University Press', 'UK', '44186555');
INSERT INTO PUBLISHER VALUES (3, 'Jarir Publishing', 'Saudi Arabia', '96614622');
INSERT INTO PUBLISHER VALUES (4, 'Al-Roya Press', 'Oman', '24480044');

INSERT INTO CUSTOMER VALUES (1001, 'Ahmed Al-Balushi', '99123456', 'ahmed.b@mail.com', 'Salalah');
INSERT INTO CUSTOMER VALUES (1002, 'Fatma Al-Shanfari', '92234567', 'fatma.s@mail.com', 'Muscat');
INSERT INTO CUSTOMER VALUES (1003, 'Salim Al-Kathiri', '91345678', 'salim.k@mail.com', 'Sohar');
INSERT INTO CUSTOMER VALUES (1004, 'Maryam Al-Hinai', '98456789', 'maryam.h@mail.com', 'Nizwa');

-- ===== 02b_insert_books =====
INSERT INTO BOOK VALUES (101, '978-0141439518', 'Pride and Prejudice', 'Jane Austen', 4.50, 2003, 'PRINTED', 2);
INSERT INTO BOOK VALUES (102, '978-9772930012', 'Arabic Grammar Basics', 'Ahmed Saleh', 3.20, 2021, 'PRINTED', 1);
INSERT INTO BOOK VALUES (103, '978-0198700012', 'Database Fundamentals', 'Mark Wilson', 12.00, 2022, 'EBOOK', 2);
INSERT INTO BOOK VALUES (104, '978-6035090334', 'Learn Python Fast', 'Sami Al-Harbi', 6.75, 2023, 'EBOOK', 3);

INSERT INTO PRINTED_BOOK VALUES (101, 432, 'Paperback');
INSERT INTO PRINTED_BOOK VALUES (102, 210, 'Hardcover');

INSERT INTO EBOOK VALUES (103, 8.5, 'PDF');
INSERT INTO EBOOK VALUES (104, 3.2, 'EPUB');

-- ===== 02c_insert_purchase =====
INSERT INTO PURCHASE VALUES (5001, 1001, 101, TO_DATE('01-11-2026','DD-MM-YYYY'), 2, 9.00);
INSERT INTO PURCHASE VALUES (5002, 1002, 103, TO_DATE('05-11-2026','DD-MM-YYYY'), 1, 12.00);
INSERT INTO PURCHASE VALUES (5003, 1003, 102, TO_DATE('10-11-2026','DD-MM-YYYY'), 3, 9.60);
INSERT INTO PURCHASE VALUES (5004, 1004, 104, TO_DATE('20-11-2026','DD-MM-YYYY'), 1, 6.75);
INSERT INTO PURCHASE VALUES (5005, 1001, 103, TO_DATE('25-11-2026','DD-MM-YYYY'), 1, 12.00);

COMMIT;

-- ===== 03_update =====
SELECT Book_ID, Title, Price FROM BOOK WHERE Book_ID = 103;

UPDATE BOOK
SET    Price = 10.50
WHERE  Book_ID = 103;

COMMIT;

SELECT Book_ID, Title, Price FROM BOOK WHERE Book_ID = 103;

-- ===== 04_alter =====
ALTER TABLE CUSTOMER ADD Membership VARCHAR2(10);

UPDATE CUSTOMER SET Membership = 'Regular';
COMMIT;

DESC CUSTOMER
SELECT Customer_ID, Customer_Name, Membership FROM CUSTOMER;

-- ===== 05_delete =====
DELETE FROM PURCHASE
WHERE  Purchase_ID = 5004;

COMMIT;

SELECT * FROM PURCHASE;

-- ===== 06_select =====
SELECT Book_ID, Title, Author, Book_Type, Price
FROM   BOOK
WHERE  Price > 4
ORDER BY Price DESC;

-- ===== 07_join =====
SELECT c.Customer_ID, c.Customer_Name, p.Purchase_ID,
       p.Purchase_Date, p.Quantity, p.Total_Amount
FROM   CUSTOMER c
JOIN   PURCHASE p ON c.Customer_ID = p.Customer_ID
ORDER BY c.Customer_ID, p.Purchase_Date;
