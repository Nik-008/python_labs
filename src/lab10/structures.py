from collections import deque


def stack_push(st, item):
    """Кладет элемент item на вершину стека."""
    st.append(item)


def stack_pop(st):
    """Снимает и возвращает верхний элемент стека или бросает IndexError."""
    if len(st) == 0:
        raise IndexError("Невозможно снять элемент: стек пуст")
    return st.pop()


def stack_peek(st):
    """Возвращает верхний элемент стека без удаления или None, если стек пуст."""
    if len(st) == 0:
        return None
    return st[-1]


def stack_is_empty(st):
    """Проверяет, пуст ли стек."""
    return len(st) == 0


def queue_enqueue(q, item):
    """Добавляет элемент item в конец очереди."""
    q.append(item)


def queue_dequeue(q):
    """Извлекает и возвращает первый элемент очереди или бросает IndexError."""
    if len(q) == 0:
        raise IndexError("Невозможно извлечь элемент: очередь пуста")
    return q.popleft()


def queue_peek(q):
    """Возвращает первый элемент очереди без удаления или None, если очередь пуста."""
    if len(q) == 0:
        return None
    return q[0]


def queue_is_empty(q):
    """Проверяет, пуста ли очередь."""
    return len(q) == 0


def is_balanced(s):
    """Проверяет, сбалансированы ли скобки (), [] и {} в строке s."""
    pairs = {")": "(", "]": "[", "}": "{"}
    opening = ("(", "[", "{")
    st = []

    for i in range(len(s)):
        ch = s[i]
        if ch in opening:
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st):
                return False
            top = stack_pop(st)
            if top != pairs[ch]:
                return False

    return stack_is_empty(st)


if __name__ == "__main__":
    # Демонстрация стека
    st = []
    stack_push(st, 10)
    stack_push(st, 20)
    print("Стек:", st, "| вершина:", stack_peek(st))
    print("Сняли:", stack_pop(st), "| пуст?:", stack_is_empty(st))

    # Демонстрация очереди
    q = deque()
    queue_enqueue(q, "A")
    queue_enqueue(q, "B")
    print("Очередь:", list(q), "| первый:", queue_peek(q))
    print("Извлекли:", queue_dequeue(q), "| пуста?:", queue_is_empty(q))

    # Демонстрация проверки скобок
    tests = ("([]{})", "([)]", "((", "", "a + (b * [c - d])")
    for i in range(len(tests)):
        t = tests[i]
        print(f"is_balanced({t!r}) -> {is_balanced(t)}")