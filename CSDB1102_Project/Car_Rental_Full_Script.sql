-- CSDB1102 Car Rental Management System - full script (Oracle)

-- ===== 01_create =====
CREATE TABLE BRANCH (
  Branch_ID     NUMBER(5)     PRIMARY KEY,
  Branch_Name   VARCHAR2(50)  NOT NULL,
  City          VARCHAR2(30)  NOT NULL,
  Branch_Phone  VARCHAR2(15)  UNIQUE
);

CREATE TABLE CUSTOMER (
  Customer_ID    NUMBER(6)     PRIMARY KEY,
  Customer_Name  VARCHAR2(60)  NOT NULL,
  Phone          VARCHAR2(15)  NOT NULL,
  Email          VARCHAR2(60)  UNIQUE,
  License_No     VARCHAR2(20)  NOT NULL UNIQUE
);

CREATE TABLE VEHICLE (
  Vehicle_ID        NUMBER(6)     PRIMARY KEY,
  Plate_No          VARCHAR2(15)  NOT NULL UNIQUE,
  Model             VARCHAR2(40)  NOT NULL,
  Manufacture_Year  NUMBER(4),
  Daily_Rate        NUMBER(6,2)   NOT NULL CHECK (Daily_Rate > 0),
  Vehicle_Type      VARCHAR2(12)  NOT NULL
                    CHECK (Vehicle_Type IN ('CAR','MOTORCYCLE')),
  Branch_ID         NUMBER(5)     NOT NULL
                    REFERENCES BRANCH(Branch_ID)
);

CREATE TABLE CAR (
  Vehicle_ID   NUMBER(6)     PRIMARY KEY
               REFERENCES VEHICLE(Vehicle_ID) ON DELETE CASCADE,
  No_Of_Seats  NUMBER(2)     NOT NULL,
  Fuel_Type    VARCHAR2(15)  DEFAULT 'Petrol'
);

CREATE TABLE MOTORCYCLE (
  Vehicle_ID       NUMBER(6)  PRIMARY KEY
                   REFERENCES VEHICLE(Vehicle_ID) ON DELETE CASCADE,
  Engine_CC        NUMBER(5)  NOT NULL,
  Helmet_Included  CHAR(1)    DEFAULT 'Y' CHECK (Helmet_Included IN ('Y','N'))
);

CREATE TABLE RENTAL (
  Rental_ID    NUMBER(8)    PRIMARY KEY,
  Customer_ID  NUMBER(6)    NOT NULL REFERENCES CUSTOMER(Customer_ID),
  Vehicle_ID   NUMBER(6)    NOT NULL REFERENCES VEHICLE(Vehicle_ID),
  Rental_Date  DATE         NOT NULL,
  Return_Date  DATE         NOT NULL,
  Total_Cost   NUMBER(8,2)  NOT NULL,
  CONSTRAINT chk_rental_dates CHECK (Return_Date >= Rental_Date)
);

-- ===== 02a_insert_branch_customer =====
INSERT INTO BRANCH VALUES (1, 'Salalah Central', 'Salalah', '23290011');
INSERT INTO BRANCH VALUES (2, 'Muscat Airport', 'Muscat', '24510022');
INSERT INTO BRANCH VALUES (3, 'Sohar City', 'Sohar', '26840033');
INSERT INTO BRANCH VALUES (4, 'Nizwa Gate', 'Nizwa', '25410044');

INSERT INTO CUSTOMER VALUES (1001, 'Ahmed Al-Balushi', '99123456', 'ahmed.b@mail.com', 'OM-784512');
INSERT INTO CUSTOMER VALUES (1002, 'Fatma Al-Shanfari', '92234567', 'fatma.s@mail.com', 'OM-665201');
INSERT INTO CUSTOMER VALUES (1003, 'Salim Al-Kathiri', '91345678', 'salim.k@mail.com', 'OM-903377');
INSERT INTO CUSTOMER VALUES (1004, 'Maryam Al-Hinai', '98456789', 'maryam.h@mail.com', 'OM-410958');

-- ===== 02b_insert_vehicles =====
INSERT INTO VEHICLE VALUES (101, '1234 AB', 'Toyota Camry', 2023, 18.00, 'CAR', 1);
INSERT INTO VEHICLE VALUES (102, '5678 RS', 'Nissan Patrol', 2024, 35.00, 'CAR', 2);
INSERT INTO VEHICLE VALUES (103, '9012 MK', 'Honda CB500', 2022, 10.00, 'MOTORCYCLE', 1);
INSERT INTO VEHICLE VALUES (104, '3456 HD', 'Yamaha MT-07', 2023, 12.00, 'MOTORCYCLE', 3);

INSERT INTO CAR VALUES (101, 5, 'Petrol');
INSERT INTO CAR VALUES (102, 7, 'Diesel');

INSERT INTO MOTORCYCLE VALUES (103, 471, 'Y');
INSERT INTO MOTORCYCLE VALUES (104, 689, 'N');

-- ===== 02c_insert_rental =====
INSERT INTO RENTAL VALUES (5001, 1001, 101, TO_DATE('01-11-2026','DD-MM-YYYY'), TO_DATE('04-11-2026','DD-MM-YYYY'), 54.00);
INSERT INTO RENTAL VALUES (5002, 1002, 103, TO_DATE('05-11-2026','DD-MM-YYYY'), TO_DATE('06-11-2026','DD-MM-YYYY'), 10.00);
INSERT INTO RENTAL VALUES (5003, 1003, 102, TO_DATE('10-11-2026','DD-MM-YYYY'), TO_DATE('15-11-2026','DD-MM-YYYY'), 175.00);
INSERT INTO RENTAL VALUES (5004, 1004, 104, TO_DATE('20-11-2026','DD-MM-YYYY'), TO_DATE('22-11-2026','DD-MM-YYYY'), 24.00);
INSERT INTO RENTAL VALUES (5005, 1001, 103, TO_DATE('25-11-2026','DD-MM-YYYY'), TO_DATE('27-11-2026','DD-MM-YYYY'), 20.00);

COMMIT;

-- ===== 03_update =====
SELECT Vehicle_ID, Model, Daily_Rate FROM VEHICLE WHERE Vehicle_ID = 103;

UPDATE VEHICLE
SET    Daily_Rate = 11.50
WHERE  Vehicle_ID = 103;

COMMIT;

SELECT Vehicle_ID, Model, Daily_Rate FROM VEHICLE WHERE Vehicle_ID = 103;

-- ===== 04_alter =====
ALTER TABLE CUSTOMER ADD Nationality VARCHAR2(30);

UPDATE CUSTOMER SET Nationality = 'Omani';
COMMIT;

DESC CUSTOMER
SELECT Customer_ID, Customer_Name, Nationality FROM CUSTOMER;

-- ===== 05_delete =====
DELETE FROM RENTAL
WHERE  Rental_ID = 5004;

COMMIT;

SELECT * FROM RENTAL;

-- ===== 06_select =====
SELECT Vehicle_ID, Model, Vehicle_Type, Daily_Rate
FROM   VEHICLE
WHERE  Daily_Rate > 11
ORDER BY Daily_Rate DESC;

-- ===== 07_join =====
SELECT c.Customer_ID, c.Customer_Name, r.Rental_ID,
       r.Rental_Date, r.Return_Date, r.Total_Cost
FROM   CUSTOMER c
JOIN   RENTAL r ON c.Customer_ID = r.Customer_ID
ORDER BY c.Customer_ID, r.Rental_Date;
