class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        return process([1] + nums + [1])

def process(data):
    N = len(data)
    memo = {}
    compute_max_coins(data, 0, N - 1, memo)
    return memo[(0, N - 1)]

def compute_max_coins(data, start, end, memo):
    N = len(data)
   
    if start >= end:
        return 0
    
    key = (start, end)
    if key in memo:
        return memo[key]

    result = 0
    for i in range(start + 1, end):
        a = compute_max_coins(data, start, i, memo)
        b = data[start] * data[i] * data[end]
        c = compute_max_coins(data, i, end, memo)
        result = max(result, a + b + c)

    memo[key] = result
    return result