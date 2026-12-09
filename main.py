"""Exact shortest paths on large sparse directed graphs.

Input (stdin):  N M Q, then M lines "u v w", then Q lines "s t", with
non-negative integer weights. Output: one exact distance per query, or -1
when the target is unreachable. Node ids may be 0-based or 1-based; the
adjacency is sized to cover either labelling, so no renumbering is needed.

Queries sharing a source share one Dijkstra run that stops as soon as its
targets settle. A lone query instead runs bidirectional Dijkstra over the
forward and reverse graphs, settling far fewer vertices on large sparse
instances. When every weight is 0 or 1, single-source runs switch to a
deque-based 0-1 BFS.
"""

import sys
from collections import deque
from heapq import heappop, heappush

INF = 1 << 62


def parse_ints(data):
    """Fastest available integer tokeniser; numpy is optional."""
    try:
        import numpy

        return numpy.fromstring(data, dtype=numpy.int64, sep=" ").tolist()
    except Exception:
        return list(map(int, data.split()))


def dijkstra(forward, source, targets):
    dist = [INF] * len(forward)
    dist[source] = 0
    heap = [(0, source)]
    remaining = set(targets)
    found = {}
    if source in remaining:
        found[source] = 0
        remaining.discard(source)
    while heap and remaining:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        if u in remaining:
            found[u] = d
            remaining.discard(u)
            if not remaining:
                break
        for v, w in forward[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    return found


def zero_one_bfs(forward, source, targets):
    dist = [INF] * len(forward)
    dist[source] = 0
    queue = deque([source])
    remaining = set(targets)
    found = {}
    if source in remaining:
        found[source] = 0
        remaining.discard(source)
    while queue and remaining:
        u = queue.popleft()
        d = dist[u]
        if u in remaining:
            found[u] = d
            remaining.discard(u)
            if not remaining:
                break
        for v, w in forward[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                if w:
                    queue.append(v)
                else:
                    queue.appendleft(v)
    return found


def bidirectional(forward, reverse, source, target):
    if source == target:
        return 0
    size = len(forward)
    dist_f = [INF] * size
    dist_b = [INF] * size
    dist_f[source] = 0
    dist_b[target] = 0
    heap_f = [(0, source)]
    heap_b = [(0, target)]
    best = INF
    while heap_f and heap_b:
        top_f = heap_f[0][0]
        top_b = heap_b[0][0]
        if top_f + top_b >= best:
            break
        if top_f <= top_b:
            d, u = heappop(heap_f)
            if d != dist_f[u]:
                continue
            if d + dist_b[u] < best:
                best = d + dist_b[u]
            for v, w in forward[u]:
                nd = d + w
                if nd < dist_f[v]:
                    dist_f[v] = nd
                    heappush(heap_f, (nd, v))
                    if nd + dist_b[v] < best:
                        best = nd + dist_b[v]
        else:
            d, u = heappop(heap_b)
            if d != dist_b[u]:
                continue
            if d + dist_f[u] < best:
                best = d + dist_f[u]
            for v, w in reverse[u]:
                nd = d + w
                if nd < dist_b[v]:
                    dist_b[v] = nd
                    heappush(heap_b, (nd, v))
                    if nd + dist_f[v] < best:
                        best = nd + dist_f[v]
    return -1 if best >= INF else best


def solve() -> None:
    data = sys.stdin.buffer.read()
    if not data.strip():
        return
    numbers = parse_ints(data)
    n, m, q = numbers[0], numbers[1], numbers[2]

    # Queries sit after the edges; peek at them first to decide whether
    # reverse adjacency is worth building for lone-query searches.
    query_start = 3 + 3 * m
    by_source = {}
    max_id = n
    for index in range(q):
        s = numbers[query_start + 2 * index]
        t = numbers[query_start + 2 * index + 1]
        by_source.setdefault(s, []).append((t, index))
        if s > max_id:
            max_id = s
        if t > max_id:
            max_id = t

    size = max_id + 1
    forward = [[] for _ in range(size)]
    forward_append = [bucket.append for bucket in forward]
    lone = sum(1 for group in by_source.values() if len(group) == 1)
    reverse = [[] for _ in range(size)] if lone else None
    max_weight = 0
    cursor = 3
    if reverse is not None:
        reverse_append = [bucket.append for bucket in reverse]
        for _ in range(m):
            u = numbers[cursor]
            v = numbers[cursor + 1]
            w = numbers[cursor + 2]
            cursor += 3
            forward_append[u]((v, w))
            reverse_append[v]((u, w))
            if w > max_weight:
                max_weight = w
    else:
        for _ in range(m):
            u = numbers[cursor]
            v = numbers[cursor + 1]
            w = numbers[cursor + 2]
            cursor += 3
            forward_append[u]((v, w))
            if w > max_weight:
                max_weight = w
    if max_weight <= 1:
        reverse = None  # 0-1 BFS beats bidirectional heap search here

    answers = [-1] * q
    for source, group in by_source.items():
        if len(group) == 1 and reverse is not None:
            target, index = group[0]
            answers[index] = bidirectional(forward, reverse, source, target)
            continue
        targets = {t for t, _ in group}
        if max_weight <= 1:
            found = zero_one_bfs(forward, source, targets)
        else:
            found = dijkstra(forward, source, targets)
        for target, index in group:
            answers[index] = found.get(target, -1)

    sys.stdout.write("\n".join(map(str, answers)))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
