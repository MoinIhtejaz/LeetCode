class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache(object):

    def __init__(self, capacity):
        self.capacity = capacity 
        self.cache = {}
        self.right = Node(0,0)
        self.left = Node(0,0)
        self.right.prev = self.left 
        self.left.next = self.right
    #the helper functions will all take node inputs
    def remove(self,node):
        prev = node.prev
        nxt = node.next 
        
        prev.next = nxt
        nxt.prev = prev 

    def insert(self, node):
        #always from the right most side
        prev = self.right.prev
        prev.next = node
        node.prev = prev

        node.next = self.right
        self.right.prev = node


    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            #this is the node
            self.remove(node)
            self.insert(node)
            return node.value
        return -1

    def put(self, key, value):
        node = Node(key, value)
        #constructing the node
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.capacity :
            #we need to evict
            lru = self.left.next 
            self.remove(lru)
            del self.cache[lru.key]

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)