class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values):
    """Создает односвязный список из обычного списка или последовательности values."""
    head = None
    for i in range(len(values) - 1, -1, -1):
        head = Node(values[i], head)
    return head


def ll_to_list(head):
    """Преобразует односвязный список в обычный список list."""
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head):
    """Возвращает количество узлов в односвязном списке."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


def ll_prepend(head, value):
    """Добавляет новый узел со значением value в начало списка."""
    return Node(value, head)


def ll_append(head, value):
    """Добавляет новый узел со значением value в конец списка."""
    new_node = Node(value)
    if head is None:
        return new_node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head


def ll_insert(head, idx, value):
    """Вставляет значение value по индексу idx или бросает IndexError."""
    length = ll_length(head)
    if idx < 0 or idx > length:
        raise IndexError("Индекс вне диапазона [0, len]")
    if idx == 0:
        return Node(value, head)
    cur = head
    for i in range(idx - 1):
        cur = cur.next
    cur.next = Node(value, cur.next)
    return head


def ll_remove(head, value):
    """Удаляет первый узел со значением value или бросает ValueError."""
    if head is None:
        raise ValueError("Значение не найдено в списке")
    if head.value == value:
        return head.next
    cur = head
    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head
        cur = cur.next
    raise ValueError("Значение не найдено в списке")


def ll_reverse(head):
    """Разворачивает односвязный список на месте и возвращает новую голову."""
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head):
    """Возвращает наглядное строковое представление списка."""
    if head is None:
        return "None"
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print("Исходный:", ll_repr(head))
    head = ll_prepend(head, 0)
    head = ll_append(head, 4)
    head = ll_insert(head, 2, 99)
    print("После вставок:", ll_repr(head))
    head = ll_remove(head, 99)
    print("После удаления 99:", ll_repr(head))
    head = ll_reverse(head)
    print("После reverse:", ll_repr(head))
    print("Длина:", ll_length(head), "| В list:", ll_to_list(head))