class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        
        adj = defaultdict(list)
        in_degree = [0] * n
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            in_degree[u] += 1
            in_degree[v] += 1


        queue = deque([i for i, x in enumerate(in_degree) if x == 1])
        remaining = n
        while remaining > 2:

            for _ in range(len(queue)):
                node = queue.popleft()
                remaining -= 1

                for nei in adj[node]:
                    in_degree[nei] -= 1
                    if in_degree[nei] == 1:
                        queue.append(nei)

        return list(queue)

