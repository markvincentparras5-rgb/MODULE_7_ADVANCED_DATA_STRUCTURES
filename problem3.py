class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, root, key):
        if root is None:
            return Node(key)

        if key < root.data:
            root.left = self._insert(root.left, key)
        elif key > root.data:
            root.right = self._insert(root.right, key)

        return root

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self._search(root.left, key)

        return self._search(root.right, key)

    def _min_value_node(self, node):
        current = node

        while current.left:
            current = current.left

        return current

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self._delete(root.left, key)

        elif key > root.data:
            root.right = self._delete(root.right, key)

        else:
            if root.left is None:
                return root.right

            if root.right is None:
                return root.left

            successor = self._min_value_node(root.right)
            root.data = successor.data
            root.right = self._delete(root.right, successor.data)

        return root

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, root, result):
        if root is None:
            return

        self._inorder(root.left, result)
        result.append(root.data)
        self._inorder(root.right, result)


if __name__ == "__main__":
    bst = BST()

    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)

    print(bst.inorder())      
    print(bst.search(35))      
    print(bst.search(99))     

    bst.delete(20)             
    bst.delete(40)             

    print(bst.inorder())       