# Check Identical Binary Trees

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def are_identical(root1, root2):

    # Both trees are empty
    if root1 is None and root2 is None:
        return True

    # One tree is empty
    if root1 is None or root2 is None:
        return False

    # Check data and subtrees
    if root1.data != root2.data:
        return False

    return (
        are_identical(root1.left, root2.left) and
        are_identical(root1.right, root2.right)
    )


# Tree 1
root1 = Node(10)
root1.left = Node(20)
root1.right = Node(30)
root1.left.left = Node(40)

# Tree 2
root2 = Node(10)
root2.left = Node(20)
root2.right = Node(30)
root2.left.left = Node(40)

# Check
if are_identical(root1, root2):
    print("Both trees are identical")
else:
    print("Both trees are not identical")