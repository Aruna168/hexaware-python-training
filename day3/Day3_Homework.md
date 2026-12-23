# Day 3 — Agile and Scrum | TMS

## Product vision
Centralize learner enrollment and attendance management to reduce manual errors and improve access to training records.

## Product backlog

| ID | Epic | Story | MoSCoW | Points |
|---|---|---|---|---:|
| EN01 | Enrollment Management | Enroll learner | Must | 3 |
| EN02 | Enrollment Management | View enrollments | Must | 2 |
| EN03 | Enrollment Management | Cancel enrollment | Should | 3 |
| AT01 | Attendance Management | Mark daily attendance | Must | 5 |
| AT02 | Attendance Management | View attendance history | Should | 3 |
| AT03 | Attendance Management | Generate attendance report | Could | 5 |

Total proposed estimate: 21 points. Estimates require developer agreement. Existing learner, batch and session records are assumed.

## Enrollment Management

### EN01 — Enroll learner
As an administrator, I want to enroll a learner in a batch so that they can participate in training.

- Given a valid learner and an available batch, when I submit enrollment, then the system creates one enrollment record.
- Given an existing active enrollment for that learner and batch, when I submit again, then the system rejects the duplicate.

INVEST: Independent of other new enrollment stories given existing master data; negotiable interface; valuable participation; estimable as validation and insertion; small single operation; testable through success and duplicate cases.

### EN02 — View enrollments
As an administrator, I want to view enrollments by batch so that I can identify registered learners.

- Given a batch with enrollments, when I select it, then its enrolled learners are displayed.
- Given a batch without enrollments, when I select it, then an empty result is displayed.

INVEST: Independent with seeded records; negotiable display; valuable roster visibility; estimable query; small read operation; testable populated and empty cases.

### EN03 — Cancel enrollment
As an administrator, I want to cancel an enrollment so that inactive learners no longer appear on active rosters.

- Given an active enrollment, when I confirm cancellation, then its status becomes cancelled and history is retained.
- Given an already cancelled enrollment, when I request cancellation, then no additional change is made and the status is reported.

INVEST: Independent with seeded enrollments; negotiable confirmation design; valuable accurate rosters; estimable status update; small operation; testable active and cancelled cases.

## Attendance Management

### AT01 — Mark daily attendance
As a trainer, I want to mark attendance for enrolled learners so that participation is recorded.

- Given an active enrollment and valid session, when I mark Present or Absent, then one attendance record is saved.
- Given an existing attendance record for that enrollment and session, when I attempt to create another, then the duplicate is rejected.

INVEST: Independent with seeded enrollments and sessions; negotiable entry interface; valuable participation tracking; estimable validation and storage; small recording workflow; testable valid and duplicate cases.

### AT02 — View attendance history
As a learner, I want to view my attendance history so that I can monitor participation.

- Given a learner with attendance records, when they request their history, then their records and dates are displayed.
- Given a learner without records, when they request history, then an empty history is displayed.

INVEST: Independent with seeded attendance; negotiable presentation; valuable self-monitoring; estimable filtered query; small read operation; testable populated and empty histories.

### AT03 — Generate attendance report
As a trainer, I want to generate a batch attendance summary so that I can identify learners needing follow-up.

- Given a batch with recorded attendance, when I request a report, then each learner's present count, recorded count and percentage are shown.
- Given a learner with no recorded sessions, when the report is generated, then their percentage is shown as not available rather than dividing by zero.

INVEST: Independent with seeded attendance; negotiable report format; valuable monitoring; estimable aggregation; small summary report; testable normal and zero-record cases.

## Definition of Ready
- User role, goal and benefit are clear.
- Acceptance criteria are testable.
- Dependencies and required data are identified.
- Priority and estimate are discussed; story is small enough for a sprint.

## Definition of Done
- Acceptance criteria are met and verified.
- Code is reviewed and relevant tests pass.
- No unresolved critical defects remain.
- Documentation is updated and the increment meets agreed quality standards.

## Proposed Sprint Goal
Enable administrators to enroll learners and view batch rosters, and trainers to record daily attendance reliably.

Suggested selection: EN01, EN02 and AT01 (10 points). This assumes master data and session records are available. Final selection depends on capacity and team agreement.

## Jira publication checklist
Project: https://aruna16.atlassian.net/jira/software/projects/TMS/backlog

1. Reuse the existing Enrollment Management epic (TMS-3, previously observed); verify current state.
2. Create or reuse Attendance Management epic.
3. Create the six stories under their corresponding epics, using the descriptions and acceptance criteria above.
4. Set MoSCoW labels and story point estimates. Jira native priority may be mapped separately.
5. Keep stories in the product backlog for this homework; do not start a sprint merely to submit the assignment.
6. Verify parent links and share the actual backlog URL.

Publication status: not performed. No Jira changes made by this document.

## Scrum revision (15 practice questions)
These are revision prompts, not a verified copy of the original MCQ paper.

1. Who orders the Product Backlog? Product Owner.
2. Who establishes Scrum and helps remove impediments? Scrum Master.
3. Who creates the Sprint plan? Developers.
4. Maximum Sprint duration? One month.
5. Daily Scrum timebox? 15 minutes.
6. Purpose of Sprint Planning? Establish why the Sprint is valuable, what can be done and how.
7. Purpose of Sprint Review? Inspect the outcome and adapt future work with stakeholders.
8. Purpose of Retrospective? Improve quality and effectiveness.
9. Product Backlog commitment? Product Goal.
10. Sprint Backlog commitment? Sprint Goal.
11. Increment commitment? Definition of Done.
12. What are story points? Relative estimates of effort, complexity and uncertainty.
13. What is velocity? Completed estimated work per sprint, a planning aid rather than a Scrum requirement.
14. What does a burndown show? Remaining work over time.
15. DoR versus DoD? Readiness criteria are an optional working agreement; DoD defines required increment quality.
