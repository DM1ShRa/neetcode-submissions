class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans =[]
        for _ in range(2):
            for j in nums:
                ans.append(j)
        return ans
        