from math import inf

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        return process(nums)


def process(data):
    N = len(data)
    min_valid = N - 1

    for i in range(N - 2, -1, -1):
        if i + data[i] >= min_valid:
            min_valid = i

    return min_valid == 0