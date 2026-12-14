# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

### Цель: реализовать базовые структуры данных (стек, очередь, связный список) без классов, сравнить их производительность и научиться думать в терминах асимптотики (O(1), O(n)).

---

## Краткая теория

### Стек (Stack)
Стек — линейная структура данных, работающая по принципу **LIFO** (*Last In, First Out* — «последним пришёл, первым ушёл»). Все операции выполняются только с вершиной стека. В Python стек удобно реализовать на базе обычного списка `list`, где вершиной является последний элемент (`st[-1]`):
* добавление на вершину (`append`) — $O(1)$ в среднем;
* снятие с вершины (`pop`) — $O(1)$;
* просмотр вершины (`st[-1]`) — $O(1)$;
* проверка на пустоту (`len(st) == 0`) — $O(1)$.

### Очередь (Queue)
Очередь — линейная структура данных, работающая по принципу **FIFO** (*First In, First Out* — «первым пришёл, первым ушёл»). Новые элементы добавляются в конец (хвост), а извлекаются из начала (головы):
* На базе обычного `list` очередь работает неэффективно: `list.pop(0)` требует $O(n)$ времени, потому что после удаления нулевого элемента все остальные элементы сдвигаются на одну позицию влево.
* Двусторонняя очередь `collections.deque` устроена как двусвязный список блоков памяти, поэтому добавление в конец (`append`), удаление из начала (`popleft`) и просмотр первого элемента (`q[0]`) выполняются за $O(1)$.

### Односвязный список (Linked List)
Односвязный список — динамическая структура данных, состоящая из узлов (`Node`). Каждый узел хранит значение (`value`) и ссылку на следующий узел (`next`). Узлы располагаются в памяти не подряд, а сам список задаётся ссылкой на первый узел (`head`):
* вставка в начало (`ll_prepend`) — $O(1)$, достаточно создать новый узел и направить его ссылку `next` на текущую голову;
* вставка в конец (`ll_append`), вставка по индексу (`ll_insert`), поиск и удаление (`ll_remove`), подсчёт длины (`ll_length`) — $O(n)$, так как требуется последовательный проход от головы по ссылкам;
* разворот списка на месте (`ll_reverse`) — $O(n)$ по времени и $O(1)$ по дополнительной памяти.

## Задание A
```py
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
```
![](../../images/lab10/structures.png)

## Задание B
```py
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
```
![](../../images/lab10/linked_list.png)

## Задание C
```py
import timeit
from collections import deque
from pathlib import Path
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n):
    """Сравнивает время n удалений из начала для list и collections.deque."""
    lst = list(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)

    dq = deque(range(n))
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)

    return t_list, t_deque


def bench_prepend(n):
    """Сравнивает время n вставок в начало для list и односвязного списка."""
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    state = [None]

    def do_ll_prepend():
        state[0] = ll_prepend(state[0], 1)

    t_ll = timeit.timeit(do_ll_prepend, number=n)

    return t_list, t_ll


def run_benchmarks():
    """Запускает замеры для n=10_000 и n=100_000, печатает таблицу и сохраняет CSV."""
    sizes = (10_000, 100_000)
    header = ("operation", "n", "list_sec", "fast_struct_sec", "speedup")
    rows = []

    print(f"{'Операция':<22} | {'n':<7} | {'list (с)':<10} | {'deque/ll (с)':<12} | {'Быстрее в'}")
    print("-" * 72)

    for n in sizes:
        t_list_q, t_deque = bench_queue(n)
        ratio_q = t_list_q / t_deque
        print(f"{'queue pop(0)/popleft':<22} | {n:<7} | {t_list_q:<10.5f} | {t_deque:<12.5f} | {ratio_q:.1f}x")
        rows.append((
            "queue_pop",
            n,
            f"{t_list_q:.6f}",
            f"{t_deque:.6f}",
            f"{ratio_q:.2f}x",
        ))

    for n in sizes:
        t_list_p, t_ll = bench_prepend(n)
        ratio_p = t_list_p / t_ll
        print(f"{'prepend insert(0)/ll':<22} | {n:<7} | {t_list_p:<10.5f} | {t_ll:<12.5f} | {ratio_p:.1f}x")
        rows.append((
            "prepend",
            n,
            f"{t_list_p:.6f}",
            f"{t_ll:.6f}",
            f"{ratio_p:.2f}x",
        ))

    out_path = Path("data/lab10/bench.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    write_csv(rows, out_path, header=header)
    print("\nРезультаты сохранены в:", out_path)


if __name__ == "__main__":
    run_benchmarks()
```
![](../../images/lab10/bench.png)

## Выводы по бенчмаркам

`list.pop(0)` удаляет первый элемент сдвигом всех оставшихся — $O(n)$ на операцию и $O(n^2)$ на `n` операций; `deque.popleft()` отвязывает элемент слева без сдвига — $O(1)$ на операцию и $O(n)$ суммарно. Поэтому при росте `n` с 10 000 до 100 000 время `list.pop(0)` выросло примерно в 162 раза (`0.00576` -> `0.93103` с), а `popleft()` — примерно в 20 раз (`0.00053` -> `0.01083` с); преимущество `deque` выросло с `10.8x` до `86.0x`.

`list.insert(0, x)` тоже сдвигает весь массив ($O(n)$ на операцию, $O(n^2)$ суммарно), а `ll_prepend` создаёт узел и переставляет одну ссылку — $O(1)$ на операцию и $O(n)$ суммарно. Время `ll_prepend` выросло с `0.00219` до `0.02235` с (ровно в 10.2 раза при росте `n` в 10 раз), а `list.insert(0, x)` — в 105 раз (`0.01646` -> `1.72578` с); преимущество выросло с `7.5x` до `77.2x`. При этом у связного списка доступ по индексу $O(n)$ и больше расход памяти на хранение ссылок, поэтому структуру выбирают под конкретную задачу.