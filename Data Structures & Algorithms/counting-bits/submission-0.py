class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for num in range(n + 1):
            num_ones = 0
            while num != 0:
                if num % 2 == 1:
                    num_ones += 1
                num = num >> 1
            res.append(num_ones)
        return res
            