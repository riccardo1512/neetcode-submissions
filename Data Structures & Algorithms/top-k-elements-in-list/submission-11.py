class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int) # num : count
        for n in nums:
            count[n] += 1

        freq = [[] for _ in range(max(count.values()) + 1)]
        for num, c in count.items():
            freq[c].append(num)

        res = []
        for i in range(len(freq) - 1, 0, - 1):
            for n in freq[i]:
                res.append(n)
                if len(res) >= k:
                    return res

        return res
            
        