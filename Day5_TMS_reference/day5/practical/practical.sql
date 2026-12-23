IF DB_ID('TMS_Practical') IS NULL CREATE DATABASE TMS_Practical;
GO
USE TMS_Practical;
GO
CREATE TABLE Learner_Practical(Learner_ID INT PRIMARY KEY,Learner_Name VARCHAR(100) NOT NULL,Email VARCHAR(100) UNIQUE);
ALTER TABLE Learner_Practical ADD City VARCHAR(100);
CREATE TABLE Course_Practical(Course_ID INT PRIMARY KEY,Course_Name VARCHAR(100) NOT NULL,Fee DECIMAL(10,2) CHECK(Fee>0));
CREATE TABLE Trainer_Practical(Trainer_ID INT PRIMARY KEY,Trainer_Name VARCHAR(100) NOT NULL,Email VARCHAR(100) UNIQUE);
CREATE TABLE Enrollment_Practical(Enrollment_ID INT PRIMARY KEY,Learner_ID INT REFERENCES Learner_Practical(Learner_ID),Course_ID INT REFERENCES Course_Practical(Course_ID));
INSERT Learner_Practical VALUES(101,'Kavya','kavya@example.com','Karur'),(102,'Arjun','arjun@example.com','Chennai'),(103,'Meera','meera@example.com','Karur');
INSERT Course_Practical VALUES(1,'Python',15000),(2,'Analytics',18000);
INSERT Trainer_Practical VALUES(1,'Priya','priya@example.com'),(2,'Rahul','rahul@example.com');
INSERT Enrollment_Practical VALUES(1,101,1),(2,102,2);
SELECT * FROM Learner_Practical; SELECT * FROM Course_Practical; SELECT * FROM Trainer_Practical; SELECT * FROM Enrollment_Practical;
SELECT * FROM Learner_Practical WHERE City='Karur';
UPDATE Course_Practical SET Fee=16000 WHERE Course_ID=1;
DELETE FROM Learner_Practical WHERE Learner_ID=103 AND NOT EXISTS(SELECT 1 FROM Enrollment_Practical WHERE Learner_ID=103);
SELECT * FROM Course_Practical; SELECT * FROM Learner_Practical;
-- Expected FK error; execute last and capture.
INSERT Enrollment_Practical VALUES(99,999,1);
