class Node:
    def __init__(self, left=None, data=None, right=None):
        self.left = left
        self.data = data
        self.right = right


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        self.root = self.r_insert(self.root, data)

    def r_insert(self, node, data):
        if node is None:
            return Node(data=data)
        if node.data > data:
            node.left = self.r_insert(node.left, data)
        elif node.data < data:
            node.right = self.r_insert(node.right, data)
        return node


    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.data)
        self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node is None:
            return
        result.append(node.data)
        self._preorder(node.left, result)
        self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node is None:
            return
        self._postorder(node.left, result)
        self._postorder(node.right, result)
        result.append(node.data)

    def search(self, key):
        node = self._search(self.root, key)
        return node.data

    def _search(self, node, key):
        if node is None:
            return
        elif node.data == key:
            return node
        result = self._search(node.left, key)
        if result is not None:
            return result
        return self._search(node.right, key)

    def minValue(self, node=None):
        if node is None:
            node = self.root
        elif node.left is None:
            return node
        return self.minValue(node.left)

    def maxValue(self, node=None):
        if node is None:
            node = self.root
        elif node.right is None:
            return node
        return self.maxValue(node.right)

    def delete(self, data):
        return self._delete(self.root, data)

    def _delete(self, node, data):
        if node is None:
            return
        elif node.data > data:
            node.left = self._delete(node.left, data)
        elif node.data < data:
            node.right = self._delete(node.right, data)
        else:
            if node.left is None and node.right is None:
                return None
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                successer = self.minValue(node.right)
                node.data = successer.data
                node.right = self._delete(node.right, successer.data)
        return node


bst = BST()

for x in [20, 40, 50, 10, 30, 60, 70, 90, 80]:
    bst.insert(x)


# print("preOrder", bst.preorder())
# print("postOrder", bst.postorder())
# print("searchData", bst.search(50))
# print("minValue",bst.minValue().data)
# print("maxValue",bst.maxValue().data)
bst.delete(40)
print("inorder", bst.inorder())
