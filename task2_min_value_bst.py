class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def find_min(root):
    if root is None:
        return None

    current = root
    while current.left is not None:
        current = current.left

    return current.key


if __name__ == "__main__":
    root = Node(20)
    root.left = Node(10)
    root.right = Node(30)
    root.left.left = Node(5)
    root.left.right = Node(15)
    root.right.right = Node(40)

    min_value = find_min(root)
    print("Найменше значення у дереві:", min_value)
