class Solution(object):
    def increasingTriplet(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        num_i = float('inf')
        num_j = float('inf')

        for i in range(len(nums)):
            if nums[i] <= num_i:
                num_i = nums[i]

            elif nums[i] <= num_j:
                num_j = nums[i]

            else:
                return True

        return False


       