from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:

        # Give ungrouped items their own groups
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build both graphs
        for i in range(n):
            for j in beforeItems[i]:

                item_graph[j].append(i)
                item_indegree[i] += 1

                if group[i] != group[j]:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sorting
        def topoSort(graph, indegree):
            queue = deque()
            order = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order

        item_order = topoSort(item_graph, item_indegree)
        group_order = topoSort(group_graph, group_indegree)

        # Check for cycles
        if len(item_order) != n or len(group_order) != m:
            return []

        groups = [[] for _ in range(m)]

        for item in item_order:
            groups[group[item]].append(item)

        ans = []

        for g in group_order:
            ans.extend(groups[g])

        return ans