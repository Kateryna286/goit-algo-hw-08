"""Напишіть алгоритм (функцію), який знаходить найменше значення у двійковому дереві пошуку або в AVL-дереві. 
Візьміть будь-яку реалізацію дерева з конспекту чи з іншого джерела."""

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

def find_min_value(root):
    """Повертає найменше значення або None, якщо дерево порожнє."""
    if root is None:
        return None
    # рухаємось ліворуч, поки можливо
    while root.left is not None:
        root = root.left
    return root.val

# Test
root = None
for key in [5, 3, 1, 4, 7, 6, 8]:
    root = insert(root, key)

min_val = find_min_value(root)
if min_val is not None:
    print(f"Мінімальне значення в дереві: {min_val}")
else:
    print("Дерево порожнє")