USE TMS_DB;
INSERT Learner VALUES(101,'Amit','amit@example.com','Chennai'),(102,'Nisha','nisha@example.com','Karur'),(103,'Ravi','ravi@example.com','Pali'),(104,'Meera','meera@example.com','Karur'),(105,'Kavya','kavya@example.com','Madurai'),(106,'Arjun','arjun@example.com','Karur');
INSERT Course VALUES(1,'Python',15000,23),(2,'Java',20000,30),(3,'Analytics',18000,25);
INSERT Trainer VALUES(1,'Bhavna','bhavna@example.com'),(2,'Amit','traineramit@example.com'),(3,'Neha','neha@example.com');
INSERT Batch VALUES(101,'Python 2026',1,1),(102,'Java 2026',2,2),(103,'Analytics 2026',3,3);
INSERT Enrollment VALUES(1,101,101,'20261214'),(2,102,101,'20261214'),(3,103,102,'20261215'),(4,104,102,'20261215'),(5,105,103,'20261216');
INSERT Attendance VALUES(1,1,'20261218','Present'),(2,2,'20261218','Present'),(3,3,'20261218','Absent'),(4,4,'20261218','Present'),(5,5,'20261218','Absent');
INSERT Assessment_Score VALUES(1,1,'Quiz',85),(2,2,'Quiz',90),(3,3,'Quiz',78),(4,4,'Quiz',88),(5,5,'Quiz',92);
