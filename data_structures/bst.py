class Node:
    def __init__(self, symbol, price):
        self.symbol = symbol
        self.price = price
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, symbol, price):
        self.root = self._insert(self.root, symbol, price)

    def _insert(self, node, symbol, price):
        if not node:
            return Node(symbol, price)
        if symbol < node.symbol:
            node.left = self._insert(node.left, symbol, price)
        elif symbol > node.symbol:
            node.right = self._insert(node.right, symbol, price)
        else:
            node.price = price
        return node

    def inorder(self):
        stocks = []
        self._inorder(self.root, stocks)
        return stocks

    def _inorder(self, node, stocks):
        if node:
            self._inorder(node.left, stocks)
            stocks.append((node.symbol, node.price))
            self._inorder(node.right, stocks)
