from collections import deque

class Node:
    def __init__(self, value):
        self.value = value
        self.left = self.right = None


def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root


def search(root, value):
    while root:
        if root.value == value:
            return True
        root = root.left if value < root.value else root.right
    return False


def inorder(root):
    result = []
    def visit(node):
        if node:
            visit(node.left)
            result.append(node.value)
            visit(node.right)
    visit(root)
    return result


def duplicates(ids):
    seen, reported = set(), set()
    result = []
    for item in ids:
        if item in seen and item not in reported:
            result.append(item)
            reported.add(item)
        seen.add(item)
    return result


def bfs(graph, start):
    if start not in graph:
        return []
    queue, seen, result = deque([start]), {start}, []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return result


def dfs(graph, start):
    if start not in graph:
        return []
    seen, result = set(), []
    def visit(node):
        if node in seen:
            return
        seen.add(node)
        result.append(node)
        for neighbor in graph.get(node, []):
            visit(neighbor)
    visit(start)
    return result


def has_cycle(graph):
    active, done = set(), set()
    def visit(node):
        if node in active:
            return True
        if node in done:
            return False
        active.add(node)
        for neighbor in graph.get(node, []):
            if visit(neighbor):
                return True
        active.remove(node)
        done.add(node)
        return False
    return any(visit(node) for node in graph)


def score_pair(scores, target):
    # Input must be sorted in ascending order.
    left, right = 0, len(scores) - 1
    while left < right:
        total = scores[left] + scores[right]
        if total == target:
            return scores[left], scores[right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def rolling_average(attendance, k=3):
    if k <= 0 or k > len(attendance):
        return []
    total = sum(attendance[:k])
    result = [total / k]
    for i in range(k, len(attendance)):
        total += attendance[i] - attendance[i-k]
        result.append(total / k)
    return result


if __name__ == '__main__':
    root = None
    for value in [50, 30, 70, 20, 40, 60, 80]:
        root = insert(root, value)
    graph = {'PB': ['AP'], 'AP': ['ML'], 'ML': [], 'SQL': ['DA'], 'DA': []}
    tests = [
        ('BST sorted traversal', inorder(root), [20,30,40,50,60,70,80]),
        ('BST existing value', search(root, 40), True),
        ('BST missing value', search(root, 99), False),
        ('BST empty', inorder(None), []),
        ('BST duplicate insertion', inorder(insert(root, 50)), [20,30,40,50,60,70,80]),
        ('Repeated IDs', duplicates([101,102,103,104,102,105,103,106]), [102,103]),
        ('Unique IDs', duplicates([101,102]), []),
        ('Repeated same ID', duplicates([101,101,101]), [101]),
        ('Empty IDs', duplicates([]), []),
        ('BFS prerequisites', bfs(graph,'PB'), ['PB','AP','ML']),
        ('DFS prerequisites', dfs(graph,'SQL'), ['SQL','DA']),
        ('Unknown course', bfs(graph,'X'), []),
        ('Acyclic graph', has_cycle(graph), False),
        ('Cyclic graph', has_cycle({'A':['B'],'B':['A']}), True),
        ('Score pair target 90', score_pair([20,30,40,50,70],90), (20,70)),
        ('No score pair', score_pair([10,20],90), None),
        ('Equal scores', score_pair([45,45],90), (45,45)),
        ('Single score', score_pair([45],90), None),
        ('Three-day average', rolling_average([60,90,90,60]), [80.0,80.0]),
        ('Short attendance', rolling_average([80,90]), []),
        ('Exact window', rolling_average([30,60,90]), [60.0]),
        ('Invalid window', rolling_average([80],0), []),
    ]
    for name, actual, expected in tests:
        assert actual == expected, (name, actual, expected)
        print(f'PASS | {name} | expected={expected!r} | actual={actual!r}')
    print(f'{len(tests)}/{len(tests)} tests passed')
