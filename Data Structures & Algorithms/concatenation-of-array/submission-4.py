class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = list()
        if len(nums) >= 1 and len(nums) <= 1000:
             ans = nums + nums
             return ans
        return nums + nums