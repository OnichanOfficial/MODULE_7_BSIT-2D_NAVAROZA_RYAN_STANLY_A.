class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

   
    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return
        current = self.root
        while True:
            if key == current.value:
                return  
            elif key < current.value:
                if current.left is None:
                    current.left = Node(key)
                    return
                current = current.left
            else:  
                if current.right is None:
                    current.right = Node(key)
                    return
                current = current.right

   
    def search(self, key):
        current = self.root
        while current:
            if key == current.value:
                return True
            elif key < current.value:
                current = current.left
            else:
                current = current.right
        return False

    
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return node

       
        if key < node.value:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.value:
            node.right = self._delete_recursive(node.right, key)
        else:
           
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            temp = self._find_min(node.right)
            node.value = temp.value
            node.right = self._delete_recursive(node.right, temp.value)

        return node

    def _find_min(self, node):
        current = node
        while current.left:
            current = current.left
        return current

   
    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)


if __name__ == "__main__":
    bst = BST()
    
    
    for val in [15, 10, 25, 4, 12, 20, 30, 10, 15]: 
        bst.insert(val)
    print("Inorder after inserts:", bst.inorder()) 
    
   
    print("Search 12:", bst.search(12))
    print("Search 99:", bst.search(99))
    
    
    bst.delete(10)
    print("Inorder after delete 10:", bst.inorder())
    bst.delete(15)
    print("Inorder after delete 15:", bst.inorder())
