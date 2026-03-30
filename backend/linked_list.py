"""Lista encadeada simples para tokens por linha."""


class ListNode:
    __slots__ = ("value", "next")

    def __init__(self, value: str) -> None:
        self.value = value
        self.next: ListNode | None = None


class LinkedList:
    def __init__(self) -> None:
        self._head: ListNode | None = None
        self._tail: ListNode | None = None

    def append(self, word: str) -> None:
        node = ListNode(word)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node

    def reverse_iterator(self):
        """Percorre do último elemento ao primeiro (sem criar lista auxiliar)."""
        if self._head is None:
            return
        stack: list[ListNode] = []
        cur = self._head
        while cur is not None:
            stack.append(cur)
            cur = cur.next
        while stack:
            yield stack.pop().value
