"""Day 1 TMS reference exercises and executable tests."""
def search_by_course(learners, course):
    return [x for x in learners if x['course'].lower() == course.lower()]


def sort_by_score(learners):
    for i in range(1, len(learners)):
        key = learners[i]
        j = i - 1
        while j >= 0 and learners[j]['score'] < key['score']:
            learners[j+1] = learners[j]
            j -= 1
        learners[j+1] = key
    return learners


def find_duplicate_enrollments(enrollments):
    seen, reported, duplicates = set(), set(), []
    for item in enrollments:
        if item in seen and item not in reported:
            duplicates.append(item)
            reported.add(item)
        seen.add(item)
    return duplicates


def attendance_percentage(present, total):
    if total < 0 or present < 0 or present > total:
        raise ValueError('Invalid attendance counts')
    return round(100 * present / total, 2) if total else 0.0


def top_two(learners):
    first = second = None
    for learner in learners:
        if first is None or learner['score'] > first['score']:
            second, first = first, learner
        elif second is None or learner['score'] > second['score']:
            second = learner
    return [x for x in (first, second) if x is not None]


def run_tests():
    a = {'id': 101, 'course': 'Python', 'score': 80}
    b = {'id': 102, 'course': 'Java', 'score': 90}
    c = {'id': 103, 'course': 'Python', 'score': 90}
    tests = [
        ('Search: multiple', lambda: search_by_course([a,b,c], 'python'), [a,c]),
        ('Search: absent', lambda: search_by_course([a,b], 'SQL'), []),
        ('Search: empty', lambda: search_by_course([], 'Python'), []),
        ('Sort: ties', lambda: sort_by_score([a,b,c]), [b,c,a]),
        ('Sort: empty', lambda: sort_by_score([]), []),
        ('Sort: single', lambda: sort_by_score([a]), [a]),
        ('Duplicates: repeated', lambda: find_duplicate_enrollments([(1,2),(1,2),(1,2)]), [(1,2)]),
        ('Duplicates: distinct', lambda: find_duplicate_enrollments([(1,2),(1,3)]), []),
        ('Duplicates: empty', lambda: find_duplicate_enrollments([]), []),
        ('Attendance: partial', lambda: attendance_percentage(3,4), 75.0),
        ('Attendance: zero total', lambda: attendance_percentage(0,0), 0.0),
        ('Attendance: full', lambda: attendance_percentage(4,4), 100.0),
        ('Top two: ties', lambda: top_two([a,b,c]), [b,c]),
        ('Top two: single', lambda: top_two([a]), [a]),
        ('Top two: empty', lambda: top_two([]), []),
    ]
    for name, fn, expected in tests:
        actual = fn()
        print(f'{name}\nExpected: {expected}\nActual: {actual}\nResult: {"PASS" if actual == expected else "FAIL"}\n')
        assert actual == expected
    print(f'{len(tests)} tests passed.')

if __name__ == '__main__':
    run_tests()
