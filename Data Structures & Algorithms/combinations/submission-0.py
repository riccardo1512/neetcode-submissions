class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []

        def dfs(i, cur, num_elements):
            if num_elements >= k:
                res.append(cur.copy())
                return

            for j in range(i, n + 1):
                cur.append(j)
                dfs(j + 1, cur, num_elements + 1)
                cur.pop()
        dfs(1, [], 0)
        return res