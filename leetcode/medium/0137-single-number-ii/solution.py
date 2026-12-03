class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0

        for b in range(32):
            bit_sum = 0

            mask = 1 << b
            for num in nums:
                if num & mask:
                    bit_sum += 1
            if bit_sum % 3:
                ans |= mask
        if ans >= (1 << 31):
            ans -= 1 << 32

        return ans