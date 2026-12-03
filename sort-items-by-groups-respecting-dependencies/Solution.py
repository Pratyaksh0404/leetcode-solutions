from collections import defaultdict, deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_graph = defaultdict(set)
        group_indeg = [0] * m

        for curr in range(n):
            g_curr = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indeg[curr] += 1
                g_prev = group[prev]
                if g_prev != g_curr and g_curr not in group_graph[g_prev]:
                    group_graph[g_prev].add(g_curr)
                    group_indeg[g_curr] += 1

        def topo(nodes, graph, indeg):
            q = deque([u for u in nodes if indeg[u] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == len(nodes) else []

        group_order = topo(range(m), group_graph, group_indeg)
        if not group_order:
            return []

        item_order = topo(range(n), item_graph, item_indeg)
        if not item_order:
            return []

        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        ans = []
        for g in group_order:
            ans.extend(grouped_items[g])
        return ans