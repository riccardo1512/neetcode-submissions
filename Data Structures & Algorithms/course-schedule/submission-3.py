class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for crs, pre in prerequisites:
            adj[pre].append(crs)

        visited = set()

        def dfs(crs):
            if crs in visited:
                return False
            
            if not adj[crs]:
                return True

            visited.add(crs)
            for nei in adj[crs]:
                if not dfs(nei):
                    return False
            visited.remove(crs)
            adj[crs] = []
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True
        