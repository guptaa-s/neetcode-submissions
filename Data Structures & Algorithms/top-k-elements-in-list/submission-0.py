class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        HashMap={}
        for i,n in enumerate(nums):
            if n in HashMap:
                HashMap[n]+=1
            else:
                HashMap[n]=1
        sorted_items = sorted(HashMap.items(), key=lambda x: x[1], reverse=True)
        return [key for key, val in sorted_items[:k]]
