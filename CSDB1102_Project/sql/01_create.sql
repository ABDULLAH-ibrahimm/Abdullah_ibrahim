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
