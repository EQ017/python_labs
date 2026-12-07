from __future__ import annotations
from typing import Any


class Node:
    def __init__(self, value: Any, next: Node | None = None):
        self.value = value
        self.next = next


def ll_from_list(values: list) -> Node | None:
    head = None

    for value in reversed(values):
        head = ll_prepend(head, value)

    return head


def ll_to_list(head: Node | None) -> list:
    values = []
    cur = head

    while cur is not None:
        values.append(cur.value)
        cur = cur.next

    return values


def ll_length(head: Node | None) -> int:
    length = 0
    cur = head

    while cur is not None:
        length += 1
        cur = cur.next

    return length


def ll_prepend(head: Node | None, value: Any) -> Node:
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    if head is None:
        return Node(value)

    cur = head

    while cur.next is not None:
        cur = cur.next

    cur.next = Node(value)

    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    if idx < 0:
        raise IndexError("Индекс вне диапазона списка")

    if idx == 0:
        return ll_prepend(head, value)

    cur = head

    for _ in range(idx - 1):
        if cur is None:
            raise IndexError("Индекс вне диапазона списка")

        cur = cur.next

    if cur is None:
        raise IndexError("Индекс вне диапазона списка")

    cur.next = Node(value, cur.next)

    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    if head is None:
        raise ValueError("Список пуст")

    if head.value == value:
        return head.next

    cur = head

    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head

        cur = cur.next

    raise ValueError("Значение не найдено в списке")


def ll_reverse(head: Node | None) -> Node | None:
    prev = None
    cur = head

    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev


def ll_repr(head: Node | None) -> str:
    parts = []
    cur = head

    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next

    parts.append("None")

    return " -> ".join(parts)


if __name__ == "__main__":
    head = ll_from_list([10, 20, 30])

    print("Исходный список:", ll_repr(head))
    print("Обычный список:", ll_to_list(head))
    print("Длина:", ll_length(head))

    head = ll_prepend(head, 5)
    print("\nВставка в начало:", ll_repr(head))

    head = ll_append(head, 40)
    print("Вставка в конец:", ll_repr(head))

    head = ll_insert(head, 2, 15)
    print("Вставка по индексу 2:", ll_repr(head))

    head = ll_remove(head, 20)
    print("Удаление значения 20:", ll_repr(head))

    print("\nДо разворота:", ll_repr(head))
    head = ll_reverse(head)
    print("После разворота:", ll_repr(head))

    print("\nПустой список:")
    empty = ll_from_list([])
    print("Представление:", ll_repr(empty))
    print("Длина:", ll_length(empty))
    print("Обычный список:", ll_to_list(empty))

    print("\nОбработка ошибок:")

    try:
        ll_insert(head, 100, 50)
    except IndexError as e:
        print(f"IndexError: {e}")

    try:
        ll_insert(head, -1, 50)
    except IndexError as e:
        print(f"IndexError: {e}")

    try:
        ll_remove(head, 100)
    except ValueError as e:
        print(f"ValueError: {e}")