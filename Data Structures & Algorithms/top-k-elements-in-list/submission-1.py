class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count ={}
        freq=[[] for _ in range(len(nums)+1)]
        for num in nums:
                count[num]=count.get(num,0)+1

        for num, f in count.items():
            freq[f].append(num)

        result = []

        for f in range(len(nums),0,-1):
            for num in freq[f]:
                result.append(num)

                if len(result)==k:
                    return result

        return result
        