class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        p1 = 0 
        p2 = 0
        while True:
            p1 = nums[p1]
            p2 = nums[nums[p2]]
            if p1 == p2:
                break

        num = 0
        while num != p1:
            num = nums[num]
            p1 = nums[p1]

        return num        