class DoubleNode:
    def __init__(self,key:int=-1,val:int =0,next:DoubleNode | None = None,prev:DoubleNode | None = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.start = DoubleNode()
        self.end = DoubleNode()
        self.start.next = self.end
        self.end.prev = self.start
        self.cache = {}

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            node = self.cache[key]
            val = node.val
            if len(self.cache)>1:
                node.prev.next,node.next.prev = node.next,node.prev
                self._place_at_start(node)
            return val

    def _place_at_start(self,node):
        curr_start = self.start.next
        self.start.next = node
        curr_start.prev = node
        node.prev,node.next = self.start,curr_start


    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.val = value
            if len(self.cache)>1:
                node.prev.next,node.next.prev = node.next,node.prev
                self._place_at_start(node)
        else:
            if len(self.cache) < self.capacity:
                node = DoubleNode(key,value)
                self._place_at_start(node)
                self.cache[key] = node

            else:
                least_used_node = self.end.prev
                del self.cache[least_used_node.key]
                least_used_node.prev.next,self.end.prev = self.end,least_used_node.prev
                node = DoubleNode(key,value)
                self.cache[key] = node
                self._place_at_start(node)

        
