class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        li={}
        for i, n in enumerate(nums):
            diff=target-n
            if diff in li:
                return [li[diff],i] 
            li[n]=i    