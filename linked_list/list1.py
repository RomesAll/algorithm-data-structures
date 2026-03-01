class Node:
    def __init__(self, value):
        self.next = None
        self.value = value

class LinkedList:
    def __init__(self, *, value=None):
        self.__head = self.__tail = None
        if value is not None:
            new_node = Node(value)
            self.__initialize(new_node)

    def __repr__(self):
        result = []
        current_node = self.__head
        if current_node is None:
            return 'Empty Linked List'
        while current_node is not None:
            result.append(str(current_node.value))
            current_node = current_node.next
        return ' -> '.join(result)

    def add_first(self, *, value):
        new_node = Node(value)
        if self.__is_empty():
            self.__initialize(new_node)
        else:
            new_node.next = self.__head
            self.__head = new_node

    def add_last(self, *, value):
        new_node = Node(value)
        if self.__is_empty():
            self.__initialize(new_node)
        else:
            self.__tail.next = new_node
            self.__tail = new_node

    def remove_first(self):
        if self.__is_empty():
            return None
        if self.__is_last_node():
            delete_node = self.__head
            self.__initialize(None)
            return delete_node
        delete_node = self.__head
        self.__head = self.__head.next
        delete_node.next = None
        return delete_node

    def remove_last(self):
        if self.__is_empty():
            return None
        if self.__is_last_node():
            delete_node = self.__tail
            self.__initialize(None)
            return delete_node
        pre_last_node = self.__find_pre_last_node()
        delete_node = self.__tail
        self.__tail = pre_last_node
        self.__tail.next = None
        return delete_node

    def remove(self, *, value):
        if self.__is_empty():
            return None
        if self.__is_last_node():
            delete_node = self.__head
            self.__initialize(None)
            return delete_node
        pre_delete_node, delete_node = self.__find_node(value=value)
        pre_delete_node.next = delete_node.next
        delete_node.next = None
        return delete_node

    def __find_pre_last_node(self):
        if self.__is_empty():
            return None
        current_node = self.__head
        while current_node is not None:
            if current_node.next.next is None:
                return current_node
            current_node = current_node.next
        return None

    def __find_node(self, *, value=None):
        if self.__is_empty():
            return None
        current_node = self.__head
        pre_current_node = None
        while current_node is not None:
            if current_node.value == value:
                return pre_current_node, current_node
            pre_current_node = current_node
            current_node = current_node.next
        return None

    def __is_empty(self) -> bool:
        return self.__head is None

    def __initialize(self, node):
        self.__head = self.__tail = node

    def __is_last_node(self) -> bool:
        return self.__head is self.__tail and self.__head.next is None