class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        k = 0
        n = len(nums)
        while i < n:
            if nums[i] == val:
                i += 1
                continue
            else:
                nums[k] = nums[i]
                k += 1
            i += 1
        return k