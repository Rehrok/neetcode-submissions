class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        return check_regex(s[::-1], p[::-1], 0, 0)

DOT = '.'
STAR = '*'

def does_match(x, y):
    return x == y or y == DOT

def check_regex(target, pattern, i, j):
    N, M = len(target), len(pattern)
    if i >= N and j >= M:
        return True

    if j >= M:
        return False

    y = pattern[j]
    if y == STAR:
        return check_star(target, pattern, i, j + 1)

    if i >= N:
        return False

    x = target[i]
    if not does_match(x, y):
        return False

    return check_regex(target, pattern, i + 1, j + 1)

def check_star(target, pattern, i, j):
    N = len(target)
    y = pattern[j]

    while True:

        if check_regex(target, pattern, i, j + 1):
            return True

        if i >= N:
            return False

        x = target[i]

        if not does_match(x, y):
            return False

        i += 1