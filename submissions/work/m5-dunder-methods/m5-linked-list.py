class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_node

    def __len__(self):
        count = 0
        for _ in self:
            count += 1
        return count

    def __iter__(self):
        curr = self.head
        while curr is not None:
            yield curr.value
            curr = curr.next

    def __contains__(self, value):
        return any(v == value for v in self)

    def __repr__(self):
        if self.head is None:
            return "empty"
        return " -> ".join(str(v) for v in self)

lst = LinkedList()
print(lst)
for v in [1,2,3]:
    lst.append(v)
print(lst)
print(len(lst), 2 in lst, 9 in lst)
print([v * 10 for v in lst])
