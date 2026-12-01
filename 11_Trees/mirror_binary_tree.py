# Mirror / Invert Binary Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def mirror_tree(root):
    if root is None:
        return None

    # Swap left and right children
    root.left, root.right = root.right, root.left

    # Recursively mirror subtrees
    mirror_tree(root.left)
    mirror_tree(root.right)

    return root


def inorder(root):
    if root is None:
        return

    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)


# Create Binary Tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)

print("Original Inorder:")
inorder(root)

mirror_tree(root)

print("\nMirror Inorder:")
inorder(root)