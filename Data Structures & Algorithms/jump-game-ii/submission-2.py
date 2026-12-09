class Solution:
    def jump(self, nums: List[int]) -> int:
        return process(nums)

def process(data):

    N = len(data)
    jumps, L, R = 0, 0, 0

    while R < N - 1:

        best = 0
        for i in range(L, R + 1):
            candidate = min(i + data[i], N - 1)
            best = max(best, candidate)

        L, R, jumps = R + 1, best, jumps + 1

    return jumps