class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        shortest_path = {}

        minHeap = [(0, (0, 0))]
        while minHeap: # (effort, (r, c))
            effort, (r, c) = heapq.heappop(minHeap)

            if (r, c) in shortest_path:
                continue

            shortest_path[(r, c)] = effort

            if r == ROWS - 1 and c == COLS - 1: # early exit
                return effort

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in shortest_path:
                    heapq.heappush(minHeap, (max(effort, abs(heights[r][c] - heights[nr][nc])), (nr, nc)))

        return shortest_path[(ROWS - 1, COLS - 1)]        