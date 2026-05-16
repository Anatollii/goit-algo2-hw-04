from collections import deque


def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    """
    BFS шукає збільшуючий шлях від source до sink.

    capacity_matrix[u][v] - максимальна пропускна здатність ребра u -> v
    flow_matrix[u][v] - поточний потік по ребру u -> v

    Залишкова пропускна здатність:
    residual_capacity = capacity_matrix[u][v] - flow_matrix[u][v]
    """

    visited = [False] * len(capacity_matrix)

    queue = deque([source])
    visited[source] = True
    parent[source] = -1

    while queue:
        current_node = queue.popleft()

        for neighbor in range(len(capacity_matrix)):
            residual_capacity = (
                capacity_matrix[current_node][neighbor]
                - flow_matrix[current_node][neighbor]
            )

            if not visited[neighbor] and residual_capacity > 0:
                parent[neighbor] = current_node
                visited[neighbor] = True

                if neighbor == sink:
                    return True

                queue.append(neighbor)

    return False


def restore_path(parent, source, sink):
    """
    Відновлює шлях від source до sink за допомогою масиву parent.

    Повертає список ребер:
    [(u, v), (u, v), ...]
    """

    path = []
    current_node = sink

    while current_node != source:
        previous_node = parent[current_node]
        path.append((previous_node, current_node))
        current_node = previous_node

    path.reverse()
    return path


def edmonds_karp(capacity_matrix, source, sink, index_to_node):
    """
    Реалізація алгоритму Едмондса-Карпа.

    Повертає:
    max_flow - максимальний потік
    flow_matrix - матрицю фактичних потоків
    steps - список покрокових шляхів
    """

    num_nodes = len(capacity_matrix)

    flow_matrix = [[0] * num_nodes for _ in range(num_nodes)]
    parent = [-1] * num_nodes
    max_flow = 0
    steps = []

    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        path = restore_path(parent, source, sink)

        path_flow = float("inf")

        for previous_node, current_node in path:
            residual_capacity = (
                capacity_matrix[previous_node][current_node]
                - flow_matrix[previous_node][current_node]
            )

            path_flow = min(path_flow, residual_capacity)

        for previous_node, current_node in path:
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow

        max_flow += path_flow

        path_as_names = [index_to_node[path[0][0]]]

        for _, to_node in path:
            path_as_names.append(index_to_node[to_node])

        steps.append((path_as_names, path_flow))

    return max_flow, flow_matrix, steps


def add_edge(capacity_matrix, node_to_index, from_node, to_node, capacity):
    """
    Додає ребро у матрицю пропускних здатностей.
    """

    from_index = node_to_index[from_node]
    to_index = node_to_index[to_node]

    capacity_matrix[from_index][to_index] = capacity


def build_terminal_store_table(steps, terminals, stores):
    """
    Формує таблицю потоків між терміналами та магазинами.

    Для цієї задачі кожен шлях має структуру:
    Джерело -> Термінал -> Склад -> Магазин -> Стік
    """

    result = {}

    for terminal in terminals:
        for store in stores:
            result[(terminal, store)] = 0

    for path_as_names, path_flow in steps:
        terminal = None
        store = None

        for node_name in path_as_names:
            if node_name in terminals:
                terminal = node_name

            if node_name in stores:
                store = node_name

        if terminal is not None and store is not None:
            result[(terminal, store)] += path_flow

    table = []

    for terminal in terminals:
        for store in stores:
            table.append((terminal, store, result[(terminal, store)]))

    return table


def print_steps(steps):
    """
    Друкує покрокові збільшуючі шляхи.
    """

    print("Покрокові шляхи збільшення потоку:")

    for step_number, (path_as_names, path_flow) in enumerate(steps, start=1):
        path_text = " -> ".join(path_as_names)
        print(f"{step_number}. {path_text} | потік: {path_flow}")


def print_terminal_store_table(table):
    """
    Друкує таблицю потоків між терміналами та магазинами.
    """

    print("\nТаблиця потоків між терміналами та магазинами:")
    print(f"{'Термінал':<12} {'Магазин':<12} {'Фактичний потік':>18}")

    for terminal, store, flow in table:
        print(f"{terminal:<12} {store:<12} {flow:>18}")


def print_used_edges(flow_matrix, node_to_index):
    """
    Друкує тільки ті ребра, по яких фактично пішов потік.
    """

    print("\nФактичні потоки по ребрах графа:")

    for from_node, from_index in node_to_index.items():
        for to_node, to_index in node_to_index.items():
            flow = flow_matrix[from_index][to_index]

            if flow > 0:
                print(f"{from_node} -> {to_node}: {flow}")


def main():
    source = "Джерело"
    sink = "Стік"

    terminals = [
        "Термінал 1",
        "Термінал 2",
    ]

    warehouses = [
        "Склад 1",
        "Склад 2",
        "Склад 3",
        "Склад 4",
    ]

    stores = [f"Магазин {number}" for number in range(1, 15)]

    nodes = [source] + terminals + warehouses + stores + [sink]

    node_to_index = {
        node_name: index
        for index, node_name in enumerate(nodes)
    }

    index_to_node = {
        index: node_name
        for node_name, index in node_to_index.items()
    }

    num_nodes = len(nodes)

    capacity_matrix = [
        [0] * num_nodes
        for _ in range(num_nodes)
    ]

    task_edges = [
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),

        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),

        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магазин 3", 20),

        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),

        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),

        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]

    source_edges = [
        ("Джерело", "Термінал 1", 60),
        ("Джерело", "Термінал 2", 55),
    ]

    sink_edges = []

    for store in stores:
        store_capacity = 0

        for from_node, to_node, capacity in task_edges:
            if to_node == store:
                store_capacity += capacity

        sink_edges.append((store, "Стік", store_capacity))

    all_edges = source_edges + task_edges + sink_edges

    for from_node, to_node, capacity in all_edges:
        add_edge(
            capacity_matrix=capacity_matrix,
            node_to_index=node_to_index,
            from_node=from_node,
            to_node=to_node,
            capacity=capacity,
        )

    max_flow, flow_matrix, steps = edmonds_karp(
        capacity_matrix=capacity_matrix,
        source=node_to_index[source],
        sink=node_to_index[sink],
        index_to_node=index_to_node,
    )

    real_nodes_count = len(terminals) + len(warehouses) + len(stores)

    print(f"Кількість реальних вершин задачі: {real_nodes_count}")
    print("Кількість технічних вершин: 2")
    print(f"Максимальний потік: {max_flow}\n")

    print_steps(steps)

    table = build_terminal_store_table(
        steps=steps,
        terminals=terminals,
        stores=stores,
    )

    print_terminal_store_table(table)
    print_used_edges(flow_matrix, node_to_index)


if __name__ == "__main__":
    main()