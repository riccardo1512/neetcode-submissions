class DSU:

    def __init__(self, n):
        self.rank = [1] * n
        self.parent = list(range(n))
        self.components = n

    def find(self, node : int) -> int:
        cur = node
        while cur != self.parent[cur]:
            self.parent[cur] = self.parent[self.parent[cur]]
            cur = self.parent[cur]
        return cur

    def union(self, u : int, v : int) -> int:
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
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        email_to_acc = {}
        
        dsu = DSU(len(accounts))
        for i, a in enumerate(accounts):
            for e in a[1:]:
                if e in email_to_acc:
                    dsu.union(i, email_to_acc[e])
                else:
                    email_to_acc[e] = i

        email_group = defaultdict(list)
        for e, i in email_to_acc.items():
            leader = dsu.find(i)
            email_group[leader].append(e)

        res = []
        for leader, emails in email_group.items():
            res.append([accounts[leader][0]] + sorted(emails))
        return res
        