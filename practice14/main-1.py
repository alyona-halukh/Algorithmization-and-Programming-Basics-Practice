from collections import deque                      # Імпортуємо двосторонню чергу deque для черги


class Stack:                                       # Оголошуємо клас Stack
    def __init__(self):                            # Конструктор викликається при створенні об'єкта Stack()
        self._items = []                           # Створюємо внутрішній список для зберігання елементів

    def push(self, item):                          # Додає елемент item на вершину стека
        self._items.append(item)                   # Додаємо item у кінець списку

    def pop(self):                                 # Знімає і повертає верхній елемент стека
        if self.is_empty():                        # Перевіряємо, чи стек порожній
            raise IndexError("pop from empty stack")# Викидаємо помилку, якщо видаляти нічого
        return self._items.pop()                   # Видаляємо останній елемент списку і повертаємо його

    def peek(self):                                # Повертає верхній елемент без видалення
        if self.is_empty():                        # Перевіряємо, чи стек порожній
            raise IndexError("peek from empty stack")# Викидаємо помилку для порожнього стека
        return self._items[-1]                     # Повертаємо останній елемент (індекс -1)

    def is_empty(self):                          # Перевіряє, чи порожній стек
        return len(self._items) == 0               # Повертає True, якщо елементів 0, інакше False

    def __len__(self):                             # Магічний метод для роботи функції len(stack)
        return len(self._items)                    # Повертає кількість елементів у стеку

    def __str__(self):                             # Магічний метод для print(stack) і str(stack)
        return f"Stack({self._items})"             # Формує читабельний рядок з елементами стека


class Queue:                                       # Оголошуємо клас Queue
    def __init__(self):                            # Конструктор викликається при створенні об'єкта Queue()
        self._items = deque()                      # Створюємо deque для швидкого popleft() за O(1)

    def enqueue(self, item):                       # Додає елемент item у кінець черги
        self._items.append(item)                   # Додаємо елемент у правий край черги

    def dequeue(self):                             # Видаляє і повертає перший елемент з початку черги
        if self.is_empty():                        # Перевіряємо, чи черга порожня
            raise IndexError("dequeue from empty queue")# Викидаємо помилку для порожньої черги
        return self._items.popleft()               # Забираємо і повертаємо лівий (перший) елемент

    def peek(self):                                # Повертає перший елемент черги без видалення
        if self.is_empty():                        # Перевіряємо, чи черга порожня
            raise IndexError("peek from empty queue")# Викидаємо помилку для порожньої черги
        return self._items[0]                      # Повертаємо перший елемент (індекс 0)

    def is_empty(self):                          # Перевіряє, чи порожня черга
        return len(self._items) == 0               # Повертає True, якщо черга порожня, інакше False

    def __len__(self):                             # Магічний метод для роботи функції len(queue)
        return len(self._items)                    # Повертає довжину черги

    def __str__(self):                             # Магічний метод для print(queue) і str(queue)
        return f"Queue({list(self._items)})"       # Перетворює deque у список для гарного виводу


if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    s.push(30)
    print(s)
    print(s.pop())
    print(s.peek())
    print(len(s))

    q = Queue()
    q.enqueue("a")
    q.enqueue("b")
    q.enqueue("c")
    print(q)
    print(q.dequeue())
    print(q.peek())
    print(len(q))