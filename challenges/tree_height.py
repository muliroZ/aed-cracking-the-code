from data_structures.node import Node


def tree_height(root: Node | None) -> int:
    if not root:
        return -1

    return max(
        1 + tree_height(root.get_left_child()),
        1 + tree_height(root.get_right_child())
    )
