# DSA - Trees Program 06: Search an Element

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Create Binary Tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)


# Search Element
def search(root, target):
    if root is None:
        return False

    if root.data == target:
        return True

    left_result = search(root.left, target)

    if left_result:
        return True

    return search(root.right, target)


# Search target
target = 50

if search(root, target):
    print(target, "Found in Binary Tree")
else:
    print(target, "Not Found in Binary Tree")