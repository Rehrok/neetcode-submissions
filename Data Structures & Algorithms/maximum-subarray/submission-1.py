from math import inf

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        return compute_max_sub_array(nums)

def compute_max_sub_array(data):
    current_sum, max_sum = -math.inf, -math.inf

    for x in data:
        current_sum = max(x, current_sum + x)
        max_sum = max(max_sum, current_sum)

    return max_sum