class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        nums = arr[::-1]
        for i in range(len(arr)-1):
            if nums[i] > nums[i+1]:
                nums[i+1] = nums[i]
        nums = nums[::-1]
        nums.append(-1)
        return nums[1:]