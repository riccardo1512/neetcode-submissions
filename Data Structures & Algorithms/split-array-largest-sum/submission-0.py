class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)

        while l < r:
            m = (l + r) // 2

            cur_sum = 0
            subarrays = 1
            for n in nums:
                if cur_sum + n > m:
                    subarrays += 1
                    cur_sum = 0
                cur_sum += n

            if subarrays <= k:
                r = m
            else:
                l = m + 1

        return r
                
        