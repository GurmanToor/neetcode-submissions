class Solution:
    def hammingWeight(self, n: int) -> int:
        bin_str = bin(n)
        res = 0
        for char in bin_str:
            if char == '1':
                res += 1
        return res