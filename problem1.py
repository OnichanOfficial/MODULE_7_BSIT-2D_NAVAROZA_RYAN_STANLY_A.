class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

root = Node(15)
root.left = Node(10)
root.right = Node(25)
root.left.left = Node(4)
root.left.right = Node(12)
root.right.left = Node(20)
root.right.right = Node(30)
root.left.left.left = Node(2)
root.left.left.right = Node(6)


def inorder(node, result=None):
    if result is None:
        result = []
    if node:
        inorder(node.left, result)
        result.append(str(node.value))
        inorder(node.right, result)
    return result

def preorder(node, result=None):
    if result is None:
        result = []
    if node:
        result.append(str(node.value))
        preorder(node.left, result)
        preorder(node.right, result)
    return result

def postorder(node, result=None):
    if result is None:
        result = []
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(str(node.value))
    return result

def level_order(root):
    result = []
    if not root:
        return result
    queue = [root]
    while queue:
        node = queue.pop(0)
        result.append(str(node.value))
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result

print("Inorder:", " ".join(inorder(root)))
print("Preorder:", " ".join(preorder(root)))
print("Postorder:", " ".join(postorder(root)))
print("Level-order:", " ".join(level_order(root)))
