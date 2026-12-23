# Task 5 — Conceptual answers
1. SQL databases use relational tables, constraints and SQL queries; NoSQL includes document, key-value, graph and wide-column models. MongoDB is document-oriented.
2. ACID: atomicity (enrollment transaction succeeds entirely or rolls back), consistency (foreign keys remain valid), isolation (concurrent transactions do not improperly interfere), durability (committed enrollment survives a crash).
3. BASE: Basically Available, Soft state, Eventual consistency. A distributed replica may temporarily show older feedback and converge later. Not all NoSQL operations follow BASE; MongoDB also supports ACID transactions.
4. Relational rows have defined columns and relationships; documents contain fields and nested objects/arrays, with optional schema validation.
5. SQL suits enrollment and attendance because keys, constraints and joins maintain consistent relationships.
6. MongoDB suits course content and feedback because documents can contain varying fields and nested topic lists.
7. Polyglot persistence uses multiple database technologies for different needs; TMS uses SQL for structured records and MongoDB for content, feedback and logs.
8. SQL Server system databases: master (instance metadata), model (template), msdb (jobs and backup history), tempdb (temporary objects and work space).
9. MongoDB system databases: admin (administrative operations), config (cluster metadata), local (instance-specific data, including replica-set oplog when applicable).
10. DELETE removes selected rows or all rows; TRUNCATE removes all rows, generally resets identity and has FK restrictions; DROP removes the table definition and data. SQL Server supports rollback of these operations in an appropriate explicit transaction.

# Task 6 — SQL types and constraints
| Type | Example | Purpose |
|---|---|---|
| INT | Learner_ID INT | Integer identifier |
| VARCHAR | Learner_Name VARCHAR(100) | Variable-length text |
| DATE | Attendance_Date DATE | Calendar date |
| DECIMAL | Fee DECIMAL(10,2) | Exact monetary amount |
| BIT | Is_Active BIT | Boolean-like flag |
| DATETIME | Created_At DATETIME | Date and time |

| Constraint | Example | Purpose |
|---|---|---|
| PRIMARY KEY | Learner_ID INT PRIMARY KEY | Unique non-null identifier |
| FOREIGN KEY | Learner_ID INT REFERENCES Learner(Learner_ID) | Valid parent reference |
| UNIQUE | Email VARCHAR(100) UNIQUE | Prevent duplicate values |
| NOT NULL | Learner_Name VARCHAR(100) NOT NULL | Require a value |
| CHECK | Fee DECIMAL(10,2) CHECK(Fee > 0) | Restrict allowed values |
| DEFAULT | City VARCHAR(100) DEFAULT 'Karur' | Supply omitted value |

A CHECK does not itself reject NULL; use NOT NULL when a value is mandatory. See types_demo.sql for executable examples.
