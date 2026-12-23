class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t)) # node, cost

        min_heap = [(0, k)] # cur_distance, node
        heapq.heapify(min_heap)
        shortest_path = {}

        while min_heap:
            cur_distance, node = heapq.heappop(min_heap)

            if node in shortest_path:
                continue

            shortest_path[node] = cur_distance

            for nei, cost in adj[node]:
                if nei not in shortest_path:
                    heapq.heappush(min_heap, (cur_distance + cost, nei))
        
        return max(shortest_path.values()) if len(shortest_path) == n else -1
        