class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        for i in range(len(nums)):
            values = [value for index, value in enumerate(nums) if index != i ]
            product = 1
            for value in values:
                product *= value
            output.append(product)
        return output