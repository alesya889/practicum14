def count_descendants(name, tree):
    """
    The function counts the number of descendants
    """
    total = 0
    if name in tree:
        for child in tree[name]:
            total = total + 1
            total = total + count_descendants(child, tree)
    return total

n = int(input())
tree = {}

for _ in range(n):
    parent, child = input().split()
    if parent not in tree:
        tree[parent] = []
    tree[parent].append(child)

target = input()

print(count_descendants(target, tree))
