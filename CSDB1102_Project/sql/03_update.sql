SELECT Vehicle_ID, Model, Daily_Rate FROM VEHICLE WHERE Vehicle_ID = 103;

UPDATE VEHICLE
SET    Daily_Rate = 11.50
WHERE  Vehicle_ID = 103;

COMMIT;

SELECT Vehicle_ID, Model, Daily_Rate FROM VEHICLE WHERE Vehicle_ID = 103;
