from collections import defaultdict


class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.left = Node(0, 0)   # dummy head (LRU)
        self.right = Node(0, 0)  # dummy tail (MRU)
        self.left.next = self.right
        self.right.prev = self.left
        self.size = 0

    def insert_right(self, node: Node) -> None:
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node
        self.size += 1

    def remove(self, node: Node) -> None:
        prev, nxt = node.prev, node.next
        prev.next = nxt
        nxt.prev = prev
        node.prev = None
        node.next = None
        self.size -= 1

    def pop_left(self) -> Node:
        if self.size == 0:
            return None
        node = self.left.next
        self.remove(node)
        return node


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.min_freq = 0
        self.key_to_node = {}                              # key -> Node
        self.freq_to_list = defaultdict(DoublyLinkedList)  # freq -> DoublyLinkedList (LRU -> MRU)

    def _update_freq(self, node: Node) -> None:
        freq = node.freq
        self.freq_to_list[freq].remove(node)
        if freq == self.min_freq and self.freq_to_list[freq].size == 0:
            self.min_freq += 1
        node.freq += 1
        self.freq_to_list[node.freq].insert_right(node)

    def get(self, key: int) -> int:
        if key not in self.key_to_node:
            return -1
        node = self.key_to_node[key]
        self._update_freq(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return

        if key in self.key_to_node:
            node = self.key_to_node[key]
            node.val = value
            self._update_freq(node)
            return

        if len(self.key_to_node) == self.capacity:
            evicted = self.freq_to_list[self.min_freq].pop_left()
            del self.key_to_node[evicted.key]

        node = Node(key, value)
        self.key_to_node[key] = node
        self.freq_to_list[1].insert_right(node)
        self.min_freq = 1