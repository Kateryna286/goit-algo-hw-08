"""Напишіть алгоритм (функцію), який знаходить суму всіх значень у двійковому дереві пошуку або в AVL-дереві. 
Візьміть будь-яку реалізацію дерева з конспекту чи з іншого джерела."""

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def preorder_sum(root):
    """Рахує суму всіх значень у дереві прямим обходом"""
    if root is None:
        return 0
    print(root.val) # Виводимо значення вузлів
    return root.val + preorder_sum(root.left) + preorder_sum(root.right)

def preorder_sum_iterative(root):
    """Повертає суму всіх значень у дереві ітеративно"""
    if root is None:
        return 0

    stack = [root]
    total = 0

    while stack:
        node = stack.pop()
        total += node.val
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return total

# Створення дерева
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)


print("Сума через прямий обхід, рекурсія:", preorder_sum(root))

print("Сума через стек (DFS), цикл:", preorder_sum_iterative(root))
