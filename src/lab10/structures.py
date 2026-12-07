from collections import deque
from typing import Any


def stack_push(st: list, item: Any) -> None:
    st.append(item)


def stack_pop(st: list) -> Any:
    if stack_is_empty(st):
        raise IndexError("Стек пуст")

    return st.pop()


def stack_peek(st: list) -> Any | None:
    if stack_is_empty(st):
        return None

    return st[-1]


def stack_is_empty(st: list) -> bool:
    return len(st) == 0


def queue_enqueue(q: deque, item: Any) -> None:
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    if queue_is_empty(q):
        raise IndexError("Очередь пуста")

    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    if queue_is_empty(q):
        return None

    return q[0]


def queue_is_empty(q: deque) -> bool:
    return len(q) == 0


def is_balanced(s: str) -> bool:
    st = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for ch in s:
        if ch in "([{":
            stack_push(st, ch)

        elif ch in pairs:
            if stack_is_empty(st):
                return False

            if stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)


if __name__ == "__main__":
    print("Стек:")
    st = []

    stack_push(st, 10)
    stack_push(st, 20)
    stack_push(st, 30)

    print("Стек:", st)
    print("Вершина:", stack_peek(st))
    print("Удалённый элемент:", stack_pop(st))
    print("Стек после удаления:", st)
    print("Стек пуст:", stack_is_empty(st))

    print("\nОчередь:")
    q = deque()

    queue_enqueue(q, 10)
    queue_enqueue(q, 20)
    queue_enqueue(q, 30)

    print("Очередь:", q)
    print("Первый элемент:", queue_peek(q))
    print("Удалённый элемент:", queue_dequeue(q))
    print("Очередь после удаления:", q)
    print("Очередь пуста:", queue_is_empty(q))

    print("\nПроверка скобок:")

    for s in ["([]{})", "([)]", "((", "", "a*(b+c)", ")("]:
        print(f"{s!r}: {is_balanced(s)}")

    print("\nОбработка ошибок:")

    try:
        stack_pop([])
    except IndexError as e:
        print(f"IndexError: {e}")

    try:
        queue_dequeue(deque())
    except IndexError as e:
        print(f"IndexError: {e}")