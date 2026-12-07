import os
from collections import defaultdict, deque

INPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "INPUT_FILE", "day06.txt"
)


def parse(text):
    """Build an undirected adjacency map from lines like '5-7,6,2'."""
    graph = defaultdict(set)
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        light, others = line.split("-")
        for other in others.split(","):
            graph[light].add(other)
            graph[other].add(light)
    return graph


def distances(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for n in graph[v]:
            if n not in dist:
                dist[n] = dist[v] + 1
                queue.append(n)
    return dist


def middle(graph):
    """The middle light is the same distance from all four corners.

    Corners are the only lights with exactly two wires. In an n x n grid
    (n odd) the middle light is n-1 steps from every corner.
    """
    corners = [v for v in graph if len(graph[v]) == 2]
    assert len(corners) == 4, corners
    dists = [distances(graph, c) for c in corners]
    side = round(len(graph) ** 0.5)
    candidates = [v for v in graph if all(d[v] == side - 1 for d in dists)]
    assert len(candidates) == 1, candidates
    return candidates[0]


def main():
    with open(INPUT_PATH) as f:
        graph = parse(f.read())
    print(f"{len(graph)} lights")
    print(middle(graph))


if __name__ == "__main__":
    example = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3\n"
    assert middle(parse(example)) == "6"
    main()
