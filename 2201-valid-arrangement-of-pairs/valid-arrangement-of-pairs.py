from collections import defaultdict


class Solution:
  def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
    graph = defaultdict(list)
    out_deg = defaultdict(int)
    in_deg = defaultdict(int)

    for start, end in pairs:
      graph[start].append(end)
      out_deg[start] += 1
      in_deg[end] += 1

    # Find the starting node of the Eulerian path if one exists
    start_node = pairs[0][0]
    for node in out_deg:
      if out_deg[node] - in_deg[node] == 1:
        start_node = node
        break

    # Post-order DFS collects nodes in reverse Eulerian path order
    path = []
    stack = [start_node]

    while stack:
      curr = stack[-1]
      if graph[curr]:
        next_node = graph[curr].pop()
        stack.append(next_node)
      else:
        path.append(stack.pop())

    path.reverse()

    # Convert consecutive nodes back into [start, end] pairs
    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]