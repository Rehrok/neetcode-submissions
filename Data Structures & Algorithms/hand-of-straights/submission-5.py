from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        return process(hand, groupSize)

def process(data, K):
    N = len(data)
    groups = N // K

    valid = N / K == N // K
    if not valid:
        return False

    counts = Counter(data)

    for x in set(counts):
        if x not in counts:
            continue

        while x - 1 in counts:
            x = x - 1

        ok = remove_straight(counts, x, K)
        if not ok:
            return False

    return len(counts) == 0


def remove_straight(counts, x, K):
    d = counts[x]

    for i in range(K):
        y = x + i
        if y not in counts or counts[y] < d:
            return False

        counts[y] -= d
        if counts[y] == 0:
            del counts[y]
    
    return True