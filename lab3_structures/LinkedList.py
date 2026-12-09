class SinglyLinkedList:
    """Односвязный список."""
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None

        def __repr__(self):
            return f'value={self.value}'

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    def append(self, value):
        """Добавить в конец."""

        raise NotImplementedError("SinglyLinkedList.append")

    def prepend(self, value):
        """Добавить в начало."""
        new_node = self.Node(value)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
            
        
        raise NotImplementedError("SinglyLinkedList.prepend")

    def get(self, index):
        """Значение по индексу; выход за границу — ошибка."""
        raise NotImplementedError("SinglyLinkedList.get")

    def remove_first(self):
        """Удалить первый элемент и вернуть его; пустой список — ошибка."""
        raise NotImplementedError("SinglyLinkedList.remove_first")