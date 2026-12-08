from math import inf
from collections import defaultdict

class Solution:
    def jump(self, nums: List[int]) -> int:
        return process(nums)

def process(data):
    N = len(data)
    
    index_to_cost = defaultdict(lambda: math.inf)
    index_to_cost[N - 1] = 0

    for i in range(N - 2, -1, -1):
        x = data[i]

        if i + x >= N - 1:
            index_to_cost[i] = 1
            continue

        for j in range(1, x + 1):
            index_to_cost[i] = min(index_to_cost[i], 1 + index_to_cost[i + j])

    return index_to_cost[0]