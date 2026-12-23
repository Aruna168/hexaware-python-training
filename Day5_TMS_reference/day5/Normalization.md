# Task 2 — Normalization
Original data: (101,Amit,Python,Bhavna,14-Dec/15-Dec), (102,Nisha,Python,Bhavna,14-Dec/16-Dec), (103,Ravi,Java,Amit,15-Dec/16-Dec).

Problems: repeating attendance dates, duplicated course/trainer details, update inconsistency, inability to insert a course without a learner, and loss of course information when the last learner is deleted.

## 1NF
One date per row; assuming one enrollment per learner/course and one attendance record per day, the key is (Learner_ID, Course, Attendance_Date).

| Learner_ID | Name | Course | Trainer | Date |
|---|---|---|---|---|
|101|Amit|Python|Bhavna|14-Dec|
|101|Amit|Python|Bhavna|15-Dec|
|102|Nisha|Python|Bhavna|14-Dec|
|102|Nisha|Python|Bhavna|16-Dec|
|103|Ravi|Java|Amit|15-Dec|
|103|Ravi|Java|Amit|16-Dec|

## 2NF
Assume Learner_ID determines Name and Course determines Trainer in this small example. Remove partial dependencies: Learner(Learner_ID PK, Name), Course(Course PK, Trainer), Enrollment(Learner_ID FK, Course FK, composite PK), Attendance(Learner_ID, Course, Date, composite PK; composite FK to Enrollment).

## 3NF and implementation
The 2NF relations above already satisfy 3NF under the stated dependencies. For the broader TMS, courses may have several batches with different trainers. Introduce independent Course and Trainer IDs, Batch linking them, Enrollment linking learner and batch, and Attendance and Assessment_Score referencing Enrollment. The seven-table ERD describes this extended implementation, not a claim that assessment data appeared in the original table. Non-key attributes describe their own entity, avoiding repeated learner names, course fees and trainer details. Foreign keys preserve references and unique constraints prevent duplicate enrollment and daily attendance. See schema.sql for keys and ERD.png for relationships. Dates in the example are interpreted as December 2026 when stored as SQL DATE.
