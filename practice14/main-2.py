class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class SinglyLinkedList:
    def __init__(self, iterable=None):
        self.head = None
        self.tail = None
        self._size = 0

        if iterable is not None:
            for item in iterable:
                self.append(item)

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty list")

        if self.head is self.tail:
            value = self.head.value
            self.head = None
            self.tail = None
            self._size = 0
            return value

        current = self.head
        while current.next is not self.tail:
            current = current.next

        value = self.tail.value
        current.next = None
        self.tail = current
        self._size -= 1
        return value

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def __len__(self):
        return self._size

    def __str__(self):
        return " -> ".join(str(x) for x in self.to_list()) or "Empty"


# Приклад використання
if __name__ == "__main__":
    ll = SinglyLinkedList([1, 2, 3])
    ll.append(4)
    print(ll)
    print(len(ll))
    print(ll.pop())
    print(ll.to_list())
    print(len(ll))