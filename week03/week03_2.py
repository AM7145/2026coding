#LeetCode 643. Maximum Average Subarray I - week03_2.py
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        total = sum(nums[:k])
        maxTotal = total
        N = len(nums)
        for i in range(k,N):
            total = total + nums[i] - nums[i-k]
            maxTotal = max(maxTotal, total)
        return maxTotal / k
