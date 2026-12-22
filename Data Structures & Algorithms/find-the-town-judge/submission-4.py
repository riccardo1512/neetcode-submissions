class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        delta_degree = [0] * (n + 1)

        for u, v in trust:
            delta_degree[u] -= 1
            delta_degree[v] += 1

        for i in range(1, n + 1):
            if delta_degree[i] == n - 1:
                return i

        return -1