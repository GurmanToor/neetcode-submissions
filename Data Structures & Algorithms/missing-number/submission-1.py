class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        xor_list1 = 0
        for num in nums:
            xor_list1 = num ^ xor_list1
        list2 = list(range(len(nums) + 1))
        xor_list2 = 0
        for num in list2:
            xor_list2 = num ^ xor_list2
        return xor_list1 ^ xor_list2