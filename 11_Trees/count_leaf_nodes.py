# DSA - Trees Program 05: Count Leaf Nodes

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


# Count Leaf Nodes
def count_leaf_nodes(root):
    if root is None:
        return 0

    # Check if node is a leaf
    if root.left is None and root.right is None:
        return 1

    return count_leaf_nodes(root.left) + count_leaf_nodes(root.right)


print("Total Leaf Nodes:", count_leaf_nodes(root))