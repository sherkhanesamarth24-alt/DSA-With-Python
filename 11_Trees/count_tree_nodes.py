# DSA - Trees Program 04: Count Total Nodes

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


# Count Total Nodes
def count_nodes(root):
    if root is None:
        return 0

    left_count = count_nodes(root.left)
    right_count = count_nodes(root.right)

    return 1 + left_count + right_count


print("Total Nodes:", count_nodes(root))