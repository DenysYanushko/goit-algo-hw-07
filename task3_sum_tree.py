class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def sum_tree(node):
    if node is None:
        return 0
    return node.value + sum_tree(node.left) + sum_tree(node.right)


if __name__ == "__main__":
    root = Node(8)
    root.left = Node(3)
    root.right = Node(10)
    root.left.left = Node(1)
    root.left.right = Node(6)
    root.right.right = Node(14)

    print("Сума всіх значень у дереві:", sum_tree(root))
