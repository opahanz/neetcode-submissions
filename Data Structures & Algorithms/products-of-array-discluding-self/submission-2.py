class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        before = []
        after = []
        product = 1
        for i in range(len(nums)):
            before.append(product)
            product *= nums[i]
        product = 1
        for i in range(-1,-len(nums)-1,-1):
            after.append(product)
            product *= nums[i]
        after.reverse()
        return [before[i] * after[i] for i in range(len(before))]
