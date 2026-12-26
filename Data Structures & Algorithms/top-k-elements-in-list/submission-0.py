class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for num in nums:
            if num in count:
                count[num]+=1
            else:
                count[num]=1

        result = []
        for _ in range(k):
            most_frequent=max(count,key=count.get)
            result.append(most_frequent)
            del count[most_frequent]

        return result
        