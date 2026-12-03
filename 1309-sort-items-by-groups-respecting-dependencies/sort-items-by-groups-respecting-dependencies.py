from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        group_adj: list[list[int]] = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                prev_group = group[prev]

                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                if prev_group != curr_group:
                    group_adj[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(nodes: list[int], adj: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(node for node in nodes if indegree[node] == 0)
            order: list[int] = []

            while queue:
                u = queue.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)

            return order if len(order) == len(nodes) else []

        sorted_groups = topo_sort(list(range(total_groups)), group_adj, group_indegree)
        if not sorted_groups:
            return []

        sorted_items = topo_sort(list(range(n)), item_adj, item_indegree)
        if not sorted_items:
            return []

        items_by_group: dict[int, list[int]] = defaultdict(list)
        for item in sorted_items:
            items_by_group[group[item]].append(item)

        result: list[int] = []
        for grp in sorted_groups:
            result.extend(items_by_group[grp])

        return result