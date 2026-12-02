USE banking_db;
INSERT IGNORE INTO customer VALUES (1001,'John Smith','john@example.test','ACTIVE'),(1002,'David Miller','david@example.test','ACTIVE'),(1003,'Sarah Wilson','sarah@example.test','ACTIVE');
INSERT IGNORE INTO loan VALUES (501,1001,'Personal',30000,25000),(502,1002,'Home',200000,180000),(503,1003,'Auto',20000,15000);
INSERT IGNORE INTO payment VALUES (901,501,'2026-12-15',850,'PENDING'),(902,502,'2026-12-20',1500,'PENDING'),(903,503,'2026-12-25',450,'PENDING');
