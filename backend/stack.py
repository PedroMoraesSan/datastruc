"""Pilha de raízes de árvores AVL."""


class Stack:
    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def is_empty(self) -> bool:
        return len(self._items) == 0
