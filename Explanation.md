# Day 1 — TMS algorithms

Reference notes for independent implementation. Run `python day1_tms.py` to reproduce the 15 tests. The accompanying test_results.txt contains actual output from the reference implementation.

| Task | Problem and approach | Data structure justification | Time | Auxiliary space (excluding output) |
|---|---|---|---|---|
| 1 | Find every learner matching a course using linear search. | List of dictionaries retains complete records and permits multiple matches. | O(n) | O(1) |
| 2 | Insert each learner into the sorted prefix in descending score order. Strict comparison preserves tie order. | List permits in-place shifting of records. | O(n²) worst; O(n) best | O(1) |
| 3 | Track seen and already reported enrollment pairs; return each duplicate once. | Sets provide expected constant-time membership. | O(n) expected | O(n) |
| 4 | Divide attended classes by total classes and multiply by 100; reject invalid counts. | Numeric variables suffice for one learner. | O(1) per learner | O(1) |
| 5 | Maintain the two highest-scoring records while traversing once. | Two references avoid sorting or storing all scores. | O(n) | O(1) |

## Assumptions
Course names are matched case-insensitively; complexity assumes bounded name lengths. Enrollment identity is a (learner ID, course ID) tuple. Zero scheduled classes returns 0% by convention. Equal scores are allowed in the top two; ties retain encounter order. Output lists for search and duplicates may require O(n) additional space.

## Theory revision (suggested questions, not verified original wording)
1. Linear versus binary search: linear search scans unsorted data in O(n); binary search halves a sorted search range in O(log n).
2. Why insertion sort? It is stable when equal keys are not shifted, in-place, and efficient for small or nearly sorted lists.
3. Why sets for duplicates? Hash-based membership is expected O(1), avoiding nested comparisons.
4. Time versus space complexity: time describes growth of operations; space describes growth of memory requirements.
5. Why single-pass top two? Maintaining two candidates avoids sorting and reduces time to O(n) with constant auxiliary space.

The exact original theory questions were not available for verification. Review these notes and write your own implementation before submission if independent work is required.
