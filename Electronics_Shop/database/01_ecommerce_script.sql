-- =====================================================================
-- MIS423 - Electronics Shop
-- 01_ecommerce_script.sql : creates the Ecommerce database and tables
-- =====================================================================
SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

DROP DATABASE IF EXISTS `Ecommerce`;
CREATE DATABASE `Ecommerce` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE `Ecommerce`;

-- ---------------------------------------------------------------------
-- Category
-- ---------------------------------------------------------------------
CREATE TABLE `Category` (
  `category_ID` INT          NOT NULL AUTO_INCREMENT,
  `name`        VARCHAR(45)  NOT NULL,
  `image`       VARCHAR(255) NULL,
  PRIMARY KEY (`category_ID`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Product  (price = original price, sold = sale price, rating out of 5)
-- ---------------------------------------------------------------------
CREATE TABLE `Product` (
  `product_ID`  INT           NOT NULL AUTO_INCREMENT,
  `category_ID` INT           NOT NULL,
  `name`        VARCHAR(100)  NOT NULL,
  `description` VARCHAR(500)  NULL,
  `price`       DECIMAL(10,2) NOT NULL,
  `sold`        DECIMAL(10,2) NULL,
  `rating`      TINYINT       NOT NULL DEFAULT 0,
  `image`       VARCHAR(255)  NULL,
  PRIMARY KEY (`product_ID`),
  INDEX `fk_Product_Category_idx` (`category_ID`),
  CONSTRAINT `fk_Product_Category`
    FOREIGN KEY (`category_ID`) REFERENCES `Category` (`category_ID`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- image  (extra gallery images of a product)
-- ---------------------------------------------------------------------
CREATE TABLE `image` (
  `image_ID`   INT          NOT NULL AUTO_INCREMENT,
  `name`       VARCHAR(255) NOT NULL,
  `product_id` INT          NOT NULL,
  PRIMARY KEY (`image_ID`),
  INDEX `fk_image_Product_idx` (`product_id`),
  CONSTRAINT `fk_image_Product`
    FOREIGN KEY (`product_id`) REFERENCES `Product` (`product_ID`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Specification
-- ---------------------------------------------------------------------
CREATE TABLE `Specification` (
  `specification_ID` INT         NOT NULL AUTO_INCREMENT,
  `name`             VARCHAR(60) NOT NULL,
  PRIMARY KEY (`specification_ID`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Product_Specification  (M:N Product <-> Specification)
-- ---------------------------------------------------------------------
CREATE TABLE `Product_Specification` (
  `product_ID`          INT          NOT NULL,
  `specification_ID`    INT          NOT NULL,
  `specification_value` VARCHAR(100) NOT NULL,
  PRIMARY KEY (`product_ID`, `specification_ID`),
  INDEX `fk_PS_Specification_idx` (`specification_ID`),
  CONSTRAINT `fk_PS_Product`
    FOREIGN KEY (`product_ID`) REFERENCES `Product` (`product_ID`),
  CONSTRAINT `fk_PS_Specification`
    FOREIGN KEY (`specification_ID`) REFERENCES `Specification` (`specification_ID`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Promotion
-- ---------------------------------------------------------------------
CREATE TABLE `Promotion` (
  `promotion_ID` INT  NOT NULL AUTO_INCREMENT,
  `from`         DATE NOT NULL,
  `to`           DATE NOT NULL,
  PRIMARY KEY (`promotion_ID`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Promotion_Item  (M:N Promotion <-> Product)
-- ---------------------------------------------------------------------
CREATE TABLE `Promotion_Item` (
  `promotion_ID` INT          NOT NULL,
  `Item_no`      INT          NOT NULL,
  `product_id`   INT          NOT NULL,
  `description`  VARCHAR(100) NOT NULL,
  `image`        VARCHAR(255) NULL,
  PRIMARY KEY (`promotion_ID`, `Item_no`),
  INDEX `fk_PI_Product_idx` (`product_id`),
  CONSTRAINT `fk_PI_Promotion`
    FOREIGN KEY (`promotion_ID`) REFERENCES `Promotion` (`promotion_ID`),
  CONSTRAINT `fk_PI_Product`
    FOREIGN KEY (`product_id`) REFERENCES `Product` (`product_ID`)
) ENGINE = InnoDB;

SET FOREIGN_KEY_CHECKS = 1;
