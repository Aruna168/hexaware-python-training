# Day 4 — Scrum simulation and DevOps
Project: TMS / EDU Connect

## 1. Sprint 1 plan
Goal: Establish the SQL Server and MongoDB database foundation and verify connectivity for training records.

| Proposed item | Points | Technical tasks | Dependency |
|---|---:|---|---|
| Learner storage | 3 | Create table, constraints, CRUD tests | SQL access |
| Course storage | 3 | Create table, validate duration, seed | SQL access |
| Trainer storage | 3 | Create table, unique email, seed | SQL access |
| Batch storage | 5 | Create table, course/trainer foreign keys | Course, trainer |
| Enrollment storage | 5 | Create table, unique learner/batch pair, test FK | Learner, batch |
| Attendance storage | 5 | Create session and attendance tables, test uniqueness | Batch, enrollment |
| Assessment storage | 5 | Create assessment and score tables, validate marks | Batch, enrollment |
| MongoDB documents | 5 | Create activity logs and system events, validate documents | MongoDB access |
| Connectivity | 3 | Configure Python drivers, environment variables, smoke tests | Both servers |

Total proposed: 37 points. This is a candidate scope, not a commitment; developers must agree on capacity and estimates. SQL and MongoDB access are dependencies. Reuse existing Jira stories rather than duplicate them. Split technical tasks under their relevant stories. Assign owners with the team and verify sprint membership before publishing.

## 2. Product backlog refinement
These are proposed refinements of Day 3, not additional duplicate tickets. Duplicate prevention can be a separately tracked technical/enabler story if required by the exercise; otherwise keep it as enrollment acceptance criteria.

| ID | Story | MoSCoW | Points |
|---|---|---|---:|
| EN01 | Enroll learner | Must | 3 |
| EN04 | Prevent duplicate enrollment | Must | 2 |
| EN02 | View enrollments | Must | 2 |
| AT01 | Record attendance | Must | 5 |
| AT04 | Update attendance | Should | 3 |
| AT03 | Generate attendance report | Could | 5 |

### EN01 — Enroll learner
As an administrator, I want to enroll a learner in a course batch so that they can participate in training.
- Given a valid learner and available batch, when enrollment is submitted, then a record is created.
- Given an invalid learner or batch, when enrollment is submitted, then the request is rejected.
INVEST: independent with master data available; negotiable interface; valuable participation; estimable insertion; small operation; testable valid/invalid requests.

### EN04 — Prevent duplicate enrollment
As an administrator, I want duplicate enrollments rejected so that rosters remain accurate.
- Given an existing active learner/batch enrollment, when the same enrollment is submitted, then no duplicate is created.
- Given a learner not enrolled in another available batch, when enrollment in that batch is submitted, then it is allowed.
INVEST: independently testable with seeded records; negotiable validation message; valuable integrity; estimable uniqueness rule; small scope; testable duplicate/distinct pairs. Depends on enrollment storage.

### EN02 — View enrollments
As an administrator, I want to view batch enrollments so that I can identify registered learners.
- Given a populated batch, when I view enrollments, then its learners are displayed.
- Given an empty batch, when I view enrollments, then an empty result is displayed.
INVEST: independent with seeded records; negotiable display; valuable roster; estimable query; small read operation; testable populated/empty results.

### AT01 — Record attendance
As a trainer, I want to record daily attendance so that participation is tracked.
- Given a valid enrollment and session, when Present or Absent is submitted, then attendance is saved.
- Given an existing attendance record for the enrollment and session, when another is submitted, then the duplicate is rejected.
INVEST: independent with seeded data; negotiable interface; valuable tracking; estimable storage; small workflow; testable valid/duplicate records.

### AT04 — Update attendance
As a trainer, I want to correct attendance so that inaccurate records can be fixed.
- Given an existing record, when a valid corrected status is submitted, then the record is updated.
- Given a nonexistent record, when an update is requested, then no record is changed and an error is returned.
INVEST: independent with seeded records; negotiable correction interface; valuable accuracy; estimable update; small operation; testable existing/missing records.

### AT03 — Generate attendance report
As a trainer, I want a batch attendance report so that I can identify learners needing follow-up.
- Given recorded attendance, when the report is requested, then present counts, recorded counts and percentages are displayed.
- Given no recorded sessions for a learner, when the report is generated, then percentage is shown as unavailable.
INVEST: independent with seeded records; negotiable format; valuable monitoring; estimable aggregation; small summary; testable normal/zero records.

## 3. Scrum simulation (illustrative, not actual meeting minutes)
### A. Impediment
ID: IMP01. SQL Server access unavailable. Impact: database schema execution and integration tests delayed. Scrum Master coordinates access with administrator/trainer; developers verify instance and credentials, continue schema design and MongoDB tasks meanwhile. Status: Open in simulation until a connection test succeeds.
### B. Retrospective
Went well: module boundaries and dependencies identified. Improve: verify environments and agree schema before implementation.
Actions: (1) Developers run connectivity smoke tests before next sprint planning; (2) team reviews schema and ownership before starting dependent tasks. Review both actions at next retrospective.
### C. Mid-sprint waitlist requirement
PO clarifies FIFO, batch capacity, duplicate prevention and notification. Developers assess effort and negotiate scope with PO without endangering Sprint Goal. Add to product backlog if not essential to current goal. Existing TMS-7 and subtasks TMS-8–11 were previously created; verify before reuse. No implementation claimed.

## 4. CI/CD and Definition of Done
| Automation | Purpose | DoD mapping |
|---|---|---|
| Lint on push/PR | Detect style and static issues | Code quality checks pass |
| Unit tests on PR | Verify CRUD validation and duplicate handling | Relevant automated tests pass |
| Integration tests | Verify database connectivity and constraints using test databases | Integration checks pass |

Workflow: commit → push → lint → unit/integration tests → peer review → merge after required checks. Store credentials in secrets; never commit them. Code review remains a human responsibility. Proposed pipeline only; not deployed.

## 5. Asynchronous stand-up (sample)
Yesterday: reviewed database schema and module dependencies.
Today: implement MongoDB collections and connectivity smoke tests.
Blockers: confirm shared schema and database configuration.
Differences: asynchronous updates are written and can be read across time zones; synchronous stand-ups allow immediate discussion but require simultaneous availability. Use follow-up discussion for blockers. Daily Scrum remains a 15-minute event for developers; async updates can support it.

## 6. Interview revision (sample questions)
1. What is Scrum? A lightweight framework for generating value through adaptive solutions to complex problems.
2. Who prioritizes the backlog? Product Owner is accountable for ordering it.
3. Who estimates work? Developers doing the work.
4. What is an impediment? An obstacle affecting progress; Scrum Master helps remove impediments.
5. Can sprint scope change? Developers and PO may negotiate scope without endangering Sprint Goal.
6. Review vs retrospective? Review inspects outcome with stakeholders; retrospective plans quality and effectiveness improvements.
7. What is velocity? Completed estimated work per sprint; a planning aid, not a productivity target.
8. What is a burndown? A chart of remaining work over time.
9. What is CI/CD? Frequent integration with automated checks and automated delivery/deployment practices.
10. DoR vs DoD? DoR is an optional readiness agreement; DoD describes required quality of the increment.

## Submission checklist
- Review and adapt this document to actual team discussion.
- Verify existing Jira epics, stories and sprint; update approved scope, tasks, estimates and dependencies.
- Submit actual Jira board link and homework document.
- Do not claim simulated blockers, retrospective outcomes or pipeline execution as real.

Jira publication pending. Exact original interview questions not recovered; revision questions are illustrative.
