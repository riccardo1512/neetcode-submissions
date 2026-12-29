class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total_sum = sum(stones)
        target = total_sum // 2
        
        dp = {0}
        for stone in stones:
            new_dp = set(dp)
            for val in dp:
                if val + stone == target:
                    return total_sum - 2 * target
                if val + stone < target:
                    new_dp.add(val + stone)
            
            dp = new_dp
        
        return total_sum - 2 * max(dp)