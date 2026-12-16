class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None


class MyLinkedList:

    def __init__(self):
        self.left = Node(0)
        self.right = Node(0)
        self.left.next = self.right
        self.right.prev = self.left

    def insert(self, prev, val):
        node = Node(val)
        node.prev = prev
        node.next = prev.next
        prev.next.prev = node
        prev.next = node

    def get(self, index):
        curr = self.left.next

        for _ in range(index):
            if curr == self.right:
                return -1
            curr = curr.next

        return curr.val if curr != self.right else -1

    def addAtHead(self, val):
        self.insert(self.left, val)

    def addAtTail(self, val):
        self.insert(self.right.prev, val)

    def addAtIndex(self, index, val):
        curr = self.left

        for _ in range(index):
            curr = curr.next
            if curr == self.right:
                return

        self.insert(curr, val)

    def deleteAtIndex(self, index):
        curr = self.left.next

        for _ in range(index):
            if curr == self.right:
                return
            curr = curr.next

        if curr != self.right:
            curr.prev.next = curr.next
            curr.next.prev = curr.prev
# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)