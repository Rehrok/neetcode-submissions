class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        return process(gas, cost)

INVALID = -1

def process(gas, cost):
    N = len(gas)

    if sum(gas) < sum(cost):
        return INVALID

    start = 0
    surplus = 0

    for i in range(N):

        surplus += gas[i] - cost[i]

        if surplus < 0:
            surplus = 0
            start = i + 1

    return start if start < N else INVALID