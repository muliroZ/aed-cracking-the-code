def has_cycle(graph: dict[str, list[str]]) -> bool:
    state = {v: 0 for v in graph}

    def dfs(v):
        state[v] = 1

        for neighbour in graph[v]:
            if state[neighbour] == 1:
                return True

            if state[neighbour] == 0:
                if dfs(neighbour):
                    return True

        state[v] = 2
        return False

    for vertice in graph:
        if state[vertice] == 0:
            if dfs(vertice):
                return True

    return False
