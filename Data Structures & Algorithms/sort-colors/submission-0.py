class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def mergeSort(arr):
            if len(arr)<=1:
                return arr
            mid= len(arr)//2
            l=mergeSort(arr[:mid])
            r=mergeSort(arr[mid:])

            return merge (l,r)

        def merge(l,r):
            res=[]
            i=0; j=0
            while i<len(l) and j<len(r):
                if l[i]<r[j]:
                    res.append(l[i])
                    i+=1
                else:
                    res.append(r[j])
                    j+=1
            res.extend(l[i:])
            res.extend(r[j:])
            return res

        nums[:]= mergeSort(nums)
        