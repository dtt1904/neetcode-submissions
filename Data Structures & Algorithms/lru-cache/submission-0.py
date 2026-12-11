class Node:
    def __init__(self, key = 0, val = 0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        #two dummy node
        self.left = Node()
        self.right = Node()
        #link 2 dummy node:
        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:
        if key not in self.cache: 
            return -1
        
        node = self.cache[key]

        #remove the node from the last:
        node.prev.next = node.next
        node.next.prev = node.prev

        #move the node to the first:
        self.left.next.prev = node
        node.next = self.left.next

        self.left.next = node
        node.prev = self.left

        return node.val

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            node = Node(key,value)
            self.cache[key] = node #add to cache

            self.left.next.prev = node
            node.next = self.left.next

            self.left.next = node
            node.prev = self.left
        if len(self.cache) > self.capacity:
            #remove the oldest node from hashmap "cache":
            del self.cache[self.right.prev.key]
            #remove the last one on the right:
            self.right.prev.prev.next = self.right
            self.right.prev = self.right.prev.prev
            
        if key in self.cache:
            #delete old node:
            node = self.cache[key]
            node.prev.next = node.next
            node.next.prev = node.prev
            
            #add new node
            self.cache[key] = Node(key,value)
            node = self.cache[key]
            self.left.next.prev = node
            node.next = self.left.next

            self.left.next = node
            node.prev = self.left

