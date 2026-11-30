class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        w=sum(nums[:k])
        currentsum=w
        for i in range(k,len(nums)):
            currentsum=currentsum-nums[i-k] +nums[i]
            w=max(w,currentsum)
        return w/k
        