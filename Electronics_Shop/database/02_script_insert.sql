-- =====================================================================
-- MIS423 - Electronics Shop
-- 02_script_insert.sql : sample data (3 categories, 15 products)
-- Changes from the starter script:
--   * added 6 mobile products and 3 gaming laptops so every category
--     has products
--   * fixed product 1 specifications (they showed Lenovo values)
--   * fixed 'GAMIN' -> 'GAMING' and removed an invisible character
-- =====================================================================
SET NAMES utf8mb4;
USE `Ecommerce`;

-- Category (3) --------------------------------------------------------
INSERT INTO `Category` (`category_ID`, `name`, `image`) VALUES
(1, 'Computers', 'Images/category_computers.jpg'),
(2, 'Mobiles',   'Images/category_mobiles.jpg'),
(3, 'Games',     'Images/category_games.jpg');

-- Product (15) --------------------------------------------------------
INSERT INTO `Product` (`product_ID`, `name`, `description`, `price`, `sold`, `rating`, `image`, `category_ID`) VALUES
-- Computers
(1,  'HP Laptop 15-dw3034nx',
     '15.6" HD, Intel Core i3-1125G4 11th Gen, 4GB RAM, 256GB SSD, Intel UHD Graphics, FreeDOS, AR-EN',
     1599.00, 1499.00, 4, 'Images/product_1.jpg', 1),
(2,  'ASUS Vivobook X513EP-EJ1142',
     '15.6 Inch FHD, Intel Core i7-1165G7, Nvidia Geforce MX330 2GB, 8GB RAM DDR4, Storage 512 SSD, AR-EN',
     1309.00, 1200.00, 5, 'Images/product_2.jpg', 1),
(3,  'HUAWEI MB D14',
     '14" Non-touch display, Intel Core i3-1115G4 processor, 8GB LPDDR4 Ram, 256GB SSD, Intel UHD Graphics, Windows 11',
     2100.00, 2000.00, 4, 'Images/product_3.jpg', 1),
(4,  '11th Generation i7',
     '1165G7 Quad Core Mini PC, Small Desktop Computer Windows 11 Pro, 32GB DDR4 RAM 512GB NVME SSD, WiFi 6, Bluetooth 5.2',
     2589.00, 2400.00, 5, 'Images/product_4.jpg', 1),
(5,  'ZORD GENESIS VALUED GAMING',
     'COMPUTER 12th GENERATION i5 PROCESSOR, GTX 1660 SUPER VIDEO CARD, 16GB MEMORY, 512GB NVME SSD, RGB COOLING',
     2999.00, 2800.00, 5, 'Images/product_5.jpg', 1),
(6,  'Desktop All in One Computer',
     '23.8 inch All in One Desktop All in One Computer, Intel Core i5-3320M Processor, 8 GB RAM, 256 GB SSD, Windows 10',
     2588.00, 2399.00, 4, 'Images/product_6.jpg', 1),
-- Mobiles (added)
(7,  'Samsung Galaxy A54 5G',
     '6.4" Super AMOLED 120Hz, 50MP Triple Camera, 5000mAh Battery, 8GB RAM, 256GB Storage, Awesome Violet',
     1899.00, 1750.00, 5, 'Images/product_7.jpg', 2),
(8,  'Apple iPhone 14',
     '6.1" Super Retina XDR Display, 12MP Dual Camera, A15 Bionic Chip, 128GB Storage, Midnight Black',
     3999.00, 3750.00, 5, 'Images/product_8.jpg', 2),
(9,  'Xiaomi Redmi Note 12',
     '6.67" AMOLED 120Hz, 50MP Camera, 5000mAh Battery, 6GB RAM, 128GB Storage, Onyx Grey',
     899.00, 799.00, 4, 'Images/product_9.jpg', 2),
(10, 'OPPO Reno 8',
     '6.4" AMOLED 90Hz, 50MP Triple Camera, 4500mAh Battery, 8GB RAM, 256GB Storage, Shimmer Gold',
     1499.00, 1350.00, 4, 'Images/product_10.jpg', 2),
(11, 'Huawei Nova 10',
     '6.67" OLED Display, 50MP Camera, 4000mAh Battery, 8GB RAM, 128GB Storage, Starry Silver',
     1299.00, 1199.00, 3, 'Images/product_11.jpg', 2),
(12, 'Samsung Galaxy S23',
     '6.1" Dynamic AMOLED 2X, 50MP Triple Camera, 3900mAh Battery, 8GB RAM, 256GB Storage, Phantom Black',
     4299.00, 3999.00, 5, 'Images/product_12.jpg', 2),
-- Games (added)
(13, 'ASUS ROG Strix Gaming',
     '15.6" FHD 144Hz, AMD Ryzen 7 6800H, NVIDIA RTX 3060 6GB, 16GB DDR5 RAM, 512GB NVMe SSD, Windows 11',
     3999.00, 3699.00, 5, 'Images/product_13.jpg', 3),
(14, 'Lenovo Legion 5 Gaming',
     '15.6" FHD 165Hz, AMD Ryzen 5 6600H, NVIDIA RTX 3050 Ti, 8GB RAM, 512GB SSD, Windows 11 Home',
     2999.00, 2750.00, 4, 'Images/product_14.jpg', 3),
(15, 'MSI Katana GF76 Gaming',
     '17.3" FHD 144Hz, Intel Core i7-12650H, NVIDIA RTX 3060, 16GB RAM, 1TB NVMe SSD, Windows 11 Home',
     3499.00, 3199.00, 4, 'Images/product_15.jpg', 3);

-- image (6) : extra gallery images --------------------------------
-- (the three gaming laptops share the same photo set: front, tent and back)
INSERT INTO `image` (`image_ID`, `name`, `product_id`) VALUES
(1, 'Images/product_14.jpg', 13),
(2, 'Images/product_15.jpg', 13),
(3, 'Images/product_13.jpg', 14),
(4, 'Images/product_15.jpg', 14),
(5, 'Images/product_13.jpg', 15),
(6, 'Images/product_14.jpg', 15);

-- Specification (8) ---------------------------------------------------
INSERT INTO `Specification` (`specification_ID`, `name`) VALUES
(1, 'Brand'),
(2, 'Model name'),
(3, 'Screen size'),
(4, 'Colour'),
(5, 'Hard disk size'),
(6, 'CPU model'),
(7, 'Installed RAM memory size'),
(8, 'Operating system');

-- Product_Specification (8) : product 1 (corrected, was Lenovo) --------
INSERT INTO `Product_Specification` (`product_ID`, `specification_ID`, `specification_value`) VALUES
(1, 1, 'HP'),
(1, 2, '15-dw3034nx'),
(1, 3, '15.6 Inches'),
(1, 4, 'Jet Black'),
(1, 5, '256 GB SSD'),
(1, 6, 'Core i3-1125G4'),
(1, 7, '4 GB'),
(1, 8, 'FreeDOS');

-- Promotion (2) -------------------------------------------------------
INSERT INTO `Promotion` (`promotion_ID`, `from`, `to`) VALUES
(1, '2023-07-01', '2023-07-08'),
(2, '2023-07-09', '2023-07-15');

-- Promotion_Item (10) : 8 in promotion 1, 2 in promotion 2 -------------
INSERT INTO `Promotion_Item` (`promotion_ID`, `Item_no`, `product_id`, `description`, `image`) VALUES
(1, 1, 1,  '60% Discount for all products',  'Images/promo_1.jpg'),
(1, 2, 2,  '30% Discount for this category', 'Images/promo_2.jpg'),
(1, 3, 3,  '20% Discount for this category', 'Images/promo_3.jpg'),
(1, 4, 4,  '20% Discount for this category', 'Images/promo_4.jpg'),
(1, 5, 5,  '60% Discount for all products',  'Images/promo_5.jpg'),
(1, 6, 6,  '30% Discount for this category', 'Images/promo_6.jpg'),
(1, 7, 1,  '20% Discount for this category', 'Images/promo_7.jpg'),
(1, 8, 3,  '20% Discount for this category', 'Images/promo_8.jpg'),
(2, 1, 7,  '30% Discount for this category', 'Images/promo_2.jpg'),
(2, 2, 13, '20% Discount for this category', 'Images/promo_1.jpg');
