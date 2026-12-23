# Day 5 — TMS database reference package

## Before running
These scripts target SQL Server and mongosh. They are reference implementations, not evidence of your own execution. Use a fresh homework database or inspect existing objects first. In SSMS run `SELECT name FROM sys.databases;` and inspect TMS_DB tables if present. In mongosh run `db.getSiblingDB('TMS_DB').getCollectionNames()`. Existing class data may conflict with sample IDs. Do not drop existing databases or rerun seeds blindly. If necessary, use a fresh database name consistently across all corresponding scripts with trainer approval. Mongo collections.js intentionally updates the existing validated_feedback validator without deleting documents; inspect existing data first. CRUD scripts intentionally modify and delete sample records. Use fresh sample data only.

## Main homework
1. SSMS: open schema.sql and execute; then seed_data.sql; then queries.sql. Capture seven table results before CRUD, WHERE, updates/deletion, joins, attendance/scores and the expected FK failure at the end. Run types_demo.sql for Task 6.
2. Mongosh: from the extracted folder, run `load('collections.js')`, `load('seed_data.js')`, `load('crud.js')` in order. Capture initial documents, filters, update/delete results, successful validated insert and expected rating-8 validation failure. If load paths fail, use absolute paths with forward slashes. A validation error at the final command is intentional.
3. Read Normalization.md, ERD.png and Concepts.md. The model assumes one attendance record per enrollment/day and one score per named assessment/enrollment. Course is derived from Batch, avoiding redundant Course_ID in Enrollment.

## Separate practical
Use practical/practical.sql in SSMS and `load('practical/practical.js')` in mongosh. Both use TMS_Practical (separate database engines). Capture table results, city filter, fee update, deletion, invalid FK, Mongo initial documents, filter, CRUD results, valid and invalid schema inserts. See practical/Answers.md.

## Screenshot checklist
- [ ] Main SQL tables and sample data
- [ ] Main SQL filters, updates, deletion and joins
- [ ] Main SQL attendance and assessment queries
- [ ] Main SQL intentional FK error
- [ ] Main Mongo collections and sample documents
- [ ] Main Mongo filters and CRUD acknowledgments
- [ ] Main Mongo valid insert and intentional validation error
- [ ] SQL types demo
- [ ] Practical SQL results and FK error
- [ ] Practical Mongo results and validation error

No database execution or screenshots are claimed by this package. JavaScript syntax can be checked independently, but actual database behavior requires your installed servers. Review and adapt the examples to your own work.
