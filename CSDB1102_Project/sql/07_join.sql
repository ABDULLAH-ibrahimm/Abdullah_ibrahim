SELECT c.Customer_ID, c.Customer_Name, r.Rental_ID,
       r.Rental_Date, r.Return_Date, r.Total_Cost
FROM   CUSTOMER c
JOIN   RENTAL r ON c.Customer_ID = r.Customer_ID
ORDER BY c.Customer_ID, r.Rental_Date;
