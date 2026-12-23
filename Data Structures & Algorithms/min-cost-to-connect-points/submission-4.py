class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj = defaultdict(list)
        for i in range(len(points) - 1):
            for j in range(i + 1, len(points)):
                xi, yi = points[i][0], points[i][1]
                xj, yj = points[j][0], points[j][1]

                distance = abs(xi - xj) + abs(yi - yj)

                adj[i].append((j, distance))
                adj[j].append((i, distance))



        min_heap = [(0, 0, -1)] # cost, node, parent
        heapq.heapify(min_heap)
        visited = set()
        mst_edges = []
        total_cost = 0

        while min_heap:
            cost, node, parent = heapq.heappop(min_heap)

            if node in visited:
                continue

            visited.add(node)
            total_cost += cost
            if parent != -1:
                mst_edges.append((parent, node, cost))


            for nei, distance in adj[node]:
                if nei not in visited:
                    heapq.heappush(min_heap, (distance, nei, node))

        return total_cost if len(mst_edges) == n - 1 else -1
                    