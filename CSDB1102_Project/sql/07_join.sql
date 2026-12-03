SELECT c.Customer_ID, c.Customer_Name, p.Purchase_ID,
       p.Purchase_Date, p.Quantity, p.Total_Amount
FROM   CUSTOMER c
JOIN   PURCHASE p ON c.Customer_ID = p.Customer_ID
ORDER BY c.Customer_ID, p.Purchase_Date;
