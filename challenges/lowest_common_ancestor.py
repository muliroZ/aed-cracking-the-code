from data_structures.node import Node


def lowest_common_ancestor(
    root: Node | None,
    value1: int,
    value2: int,
) -> int:
    atual = root

    while atual:
        if value1 < atual.get_value() and value2 < atual.get_value():
            atual = atual.get_left_child()

        elif value1 > atual.get_value() and value2 > atual.get_value():
            atual = atual.get_right_child()

        else:
            return atual.get_value()

    return None
