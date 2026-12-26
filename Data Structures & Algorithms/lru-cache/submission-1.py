class Node:
    def __init__(self, key, val, prev, next):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.count = 0
        self.hm = {}
        self.head = None
        self.tail = None

    def get(self, key: int) -> int:
        if key not in self.hm:
            return -1
        node = self.hm[key]
        if self.count == 1 or node == self.tail:
            return node.val
        if node == self.head:
            self.head = node.next
            self.head.prev = None
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
            node.next = None
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
            node.next = None
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.hm:
            node = self.hm[key]
            node.val = value
            if self.count == 1 or node == self.tail:
                return
            if node == self.head:
                self.head = node.next
                self.head.prev = None
                self.tail.next = node
                node.prev = self.tail
                self.tail = node
                node.next = None
            else:
                node.prev.next = node.next
                node.next.prev = node.prev
                self.tail.next = node
                node.prev = self.tail
                self.tail = node
                node.next = None
        else:
            self.count += 1
            node = Node(key, value, None, None)
            self.hm[key] = node
            if self.count == 1:
                self.head = node
                self.tail = node
            else:
                self.tail.next = node
                node.prev = self.tail
                self.tail = node

            if self.count > self.capacity:
                old_head = self.head
                new_head = self.head.next
                self.head.next = None
                new_head.prev = None
                self.head = new_head
                self.count -= 1
                del self.hm[old_head.key]
        
