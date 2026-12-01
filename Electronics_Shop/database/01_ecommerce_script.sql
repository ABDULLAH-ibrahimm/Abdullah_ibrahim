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
  `id`    INT          NOT NULL AUTO_INCREMENT,
  `name`  VARCHAR(45)  NOT NULL,
  `image` VARCHAR(255) NULL,
  PRIMARY KEY (`id`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Product  (price = original price, sold = sale price, rating out of 5)
-- ---------------------------------------------------------------------
CREATE TABLE `Product` (
  `id`          INT           NOT NULL AUTO_INCREMENT,
  `name`        VARCHAR(100)  NOT NULL,
  `description` VARCHAR(500)  NULL,
  `price`       DECIMAL(10,2) NOT NULL,
  `sold`        DECIMAL(10,2) NULL,
  `rating`      TINYINT       NOT NULL DEFAULT 0,
  `image`       VARCHAR(255)  NULL,
  `category_id` INT           NOT NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_Product_Category_idx` (`category_id`),
  CONSTRAINT `fk_Product_Category`
    FOREIGN KEY (`category_id`) REFERENCES `Category` (`id`)
    ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- image  (extra gallery images for a product)
-- ---------------------------------------------------------------------
CREATE TABLE `image` (
  `id`         INT          NOT NULL AUTO_INCREMENT,
  `url`        VARCHAR(255) NOT NULL,
  `product_id` INT          NOT NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_image_Product_idx` (`product_id`),
  CONSTRAINT `fk_image_Product`
    FOREIGN KEY (`product_id`) REFERENCES `Product` (`id`)
    ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Specification  (names: Brand, Model name, Screen size ...)
-- ---------------------------------------------------------------------
CREATE TABLE `Specification` (
  `id`   INT         NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(60) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Product_Specification  (M:N Product <-> Specification + value)
-- ---------------------------------------------------------------------
CREATE TABLE `Product_Specification` (
  `product_id`       INT          NOT NULL,
  `specification_id` INT          NOT NULL,
  `value`            VARCHAR(100) NOT NULL,
  PRIMARY KEY (`product_id`, `specification_id`),
  INDEX `fk_PS_Specification_idx` (`specification_id`),
  CONSTRAINT `fk_PS_Product`
    FOREIGN KEY (`product_id`) REFERENCES `Product` (`id`)
    ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `fk_PS_Specification`
    FOREIGN KEY (`specification_id`) REFERENCES `Specification` (`id`)
    ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Promotion
-- ---------------------------------------------------------------------
CREATE TABLE `Promotion` (
  `id`         INT  NOT NULL AUTO_INCREMENT,
  `start_date` DATE NOT NULL,
  `end_date`   DATE NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- Promotion_Item  (M:N Promotion <-> Product)
-- ---------------------------------------------------------------------
CREATE TABLE `Promotion_Item` (
  `id`           INT          NOT NULL AUTO_INCREMENT,
  `promotion_id` INT          NOT NULL,
  `product_id`   INT          NOT NULL,
  `description`  VARCHAR(100) NOT NULL,
  `image`        VARCHAR(255) NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_PI_Promotion_idx` (`promotion_id`),
  INDEX `fk_PI_Product_idx` (`product_id`),
  CONSTRAINT `fk_PI_Promotion`
    FOREIGN KEY (`promotion_id`) REFERENCES `Promotion` (`id`)
    ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `fk_PI_Product`
    FOREIGN KEY (`product_id`) REFERENCES `Product` (`id`)
    ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE = InnoDB;

SET FOREIGN_KEY_CHECKS = 1;
