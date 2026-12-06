from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1
        start = pairs[0][0]
        for node, diff in degree.items():
            if diff == 1:
                start = node
                break
        stack = [start]
        ans = []
        while stack:
            while graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
            ans.append(stack.pop())
            
        ans.reverse()
        return [[ans[i], ans[i + 1]] for i in range(len(ans) - 1)]