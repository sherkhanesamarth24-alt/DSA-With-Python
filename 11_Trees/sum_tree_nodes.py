# Sum of All Nodes in Binary Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def sum_of_nodes(root):
    if root is None:
        return 0

    return root.data + sum_of_nodes(root.left) + sum_of_nodes(root.right)


# Create Binary Tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)

# Calculate sum
total = sum_of_nodes(root)

print("Sum of all nodes:", total)