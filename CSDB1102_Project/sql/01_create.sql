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
