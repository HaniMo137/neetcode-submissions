class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i, j = 0, len(nums)-1
        while i <= j:
            m = (i+j)//2
            if nums[m] == target :
                return m
            if nums[j] == target:
                return j
            if nums[i] == target :
                return i
            if nums[m] > nums[j] and target < nums[j] :
                i = m+1
            elif nums[m] < nums[i] and target > nums[i] :
                j = m-1
            elif nums[m] > target:
                j = m-1
            else :
                i = m+1
        
        return -1        