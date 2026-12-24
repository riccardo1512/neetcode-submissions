class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        res = 0
        carry = 0
        for i in range(32):
            bit_a = (a >> i) & 1
            bit_b = (b >> i) & 1

            sum_bit = bit_a ^ bit_b ^ carry
            res |= sum_bit << i

            carry = (bit_a & bit_b) | (bit_a & carry) | (bit_b & carry)

        if (res >> 31) & 1:
            res = ~(res ^ 0xFFFFFFFF)

        return res
        