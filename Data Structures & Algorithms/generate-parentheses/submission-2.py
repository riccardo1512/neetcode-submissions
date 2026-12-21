class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(opened, closed, cur):
            if opened == closed == n:
                res.append(''.join(cur))
                return

            if opened < n:
                cur.append('(')
                dfs(opened + 1, closed, cur)
                cur.pop()
            if closed < opened:
                cur.append(')')
                dfs(opened, closed + 1, cur)
                cur.pop()
        
        dfs(0, 0, [])
        return res
        