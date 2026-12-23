USE TMS_DB;
SELECT * FROM Learner; SELECT * FROM Course; SELECT * FROM Trainer; SELECT * FROM Batch; SELECT * FROM Enrollment; SELECT * FROM Attendance; SELECT * FROM Assessment_Score;
SELECT * FROM Learner WHERE City='Karur';
UPDATE Learner SET City='Coimbatore' WHERE Learner_ID=101;
UPDATE Course SET Fee=16000 WHERE Course_ID=1;
DELETE FROM Learner WHERE Learner_ID=106 AND NOT EXISTS(SELECT 1 FROM Enrollment WHERE Learner_ID=106);
SELECT l.Learner_Name,c.Course_Name,b.Batch_Name,t.Trainer_Name FROM Enrollment e JOIN Learner l ON e.Learner_ID=l.Learner_ID JOIN Batch b ON e.Batch_ID=b.Batch_ID JOIN Course c ON b.Course_ID=c.Course_ID JOIN Trainer t ON b.Trainer_ID=t.Trainer_ID;
SELECT l.Learner_Name,a.Attendance_Date,a.Status FROM Attendance a JOIN Enrollment e ON a.Enrollment_ID=e.Enrollment_ID JOIN Learner l ON e.Learner_ID=l.Learner_ID;
SELECT l.Learner_Name,s.Assessment_Name,s.Score FROM Assessment_Score s JOIN Enrollment e ON s.Enrollment_ID=e.Enrollment_ID JOIN Learner l ON e.Learner_ID=l.Learner_ID;
-- Deliberate FK failure: run separately and capture error.
INSERT Enrollment VALUES(99,999,101,'20261218');
