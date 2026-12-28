class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)
        res = r

        while l <= r:
            m = (l + r) // 2

            cur_sum = 0
            subarrays = 1
            for n in nums:
                if cur_sum + n > m:
                    subarrays += 1
                    cur_sum = 0
                cur_sum += n

            if subarrays <= k:
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1

        return res