class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        prefixSum = [0] * (n + 1)
        for i in range(n):
            prefixSum[i + 1] = prefixSum[i] + nums[i]

        res = float("inf")
        for i in range(n):
            l, r = i, n

            while l < r:
                m = (l + r) // 2
                cur_sum = prefixSum[m + 1] - prefixSum[i]

                if cur_sum >= target:
                    r = m
                else:
                    l = m + 1
            
            if l != n:
                res = min(res, l - i + 1)

        return res if res != float("inf") else 0