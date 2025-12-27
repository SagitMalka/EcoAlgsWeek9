from math import expm1
from typing import List

def generalized_median(values: List[float]) -> float:
    values = sorted(values)
    return values[(len(values) - 1) // 2]


def compute_budget(
    total_budget: float,
    citizen_votes: List[List[float]],
    eps: float = 1e-6
) -> List[float]:
    """
    calculates the budget with generalized median algorithm with linear phantoms functions and binary search
    """
    n = len(citizen_votes)
    m = len(citizen_votes[0])
    C = total_budget

    # phantom function
    def phantom(i: int, t: float) -> float:
        return C * min(1.0, i * t)

    # calcs budget for a given t
    def budget_for_t(t: float) -> List[float]:
        phantoms = [phantom(i, t) for i in range(1, n)]
        result = []
        for j in range(m):
            votes_j = [citizen_votes[i][j] for i in range(n)]
            all_votes = votes_j + phantoms
            result.append(generalized_median(all_votes))
        return result

    # budget sum for a given t
    def total_for_t(t: float) -> float:
        return sum(budget_for_t(t))

    # binary search on t in [0, 1]
    low, high = 0.0, 1.0
    while high - low > eps:
        mid = (low + high) / 2
        if total_for_t(mid) < C:
            low = mid
        else:
            high = mid

    return budget_for_t((low + high) / 2)


def main():
    total_budget = 100
    citizen_votes = [[100, 0, 0], [0, 0, 100]]
    result = compute_budget(total_budget, citizen_votes)
    print([round(x) for x in result])

    result2 = compute_budget(60, [
    [60, 0],
    [60, 0],
    [0, 60]])

    print([round(x) for x in result2])

    result3 = compute_budget(30, [
    [10, 10, 10],
    [0, 15, 15],
    [15, 15, 0]])

    print([round(x) for x in result3])



if __name__ == "__main__":
    main()