class DSU:

    def __init__(self, n):
        self.rank = [1] * n
        self.parent = list(range(n))
        self.components = n

    def find(self, node):
        cur = node
        while cur != self.parent[cur]:
            self.parent[cur] = self.parent[self.parent[cur]]
            cur = self.parent[cur]
        return cur

    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)

        if pu == pv:
            return False

        if self.rank[pv] > self.rank[pu]:
            pu, pv = pv, pu

        self.parent[pv] = pu
        self.rank[pu] += self.rank[pv]
        self.components -= 1
        return True

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        edges = []
        for i in range(len(points) - 1):
            for j in range(i + 1, len(points)):
                xi, yi = points[i][0], points[i][1]
                xj, yj = points[j][0], points[j][1]

                distance = abs(xi - xj) + abs(yi - yj)

                edges.append((i, j, distance))

        edges.sort(key = lambda x : x[2])

        dsu = DSU(n)

        res = 0
        for i, j, distance in edges:
            if dsu.union(i, j):
                res += distance
        return res