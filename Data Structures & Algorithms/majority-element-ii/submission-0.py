class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        count = {}
        freq = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, f in count.items():
            freq[f].append(num)

        result = []

        for f in range(len(nums), len(nums) // 3, -1):
            for num in freq[f]:
                result.append(num)

        return result