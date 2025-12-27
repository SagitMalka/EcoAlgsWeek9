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
    מחשב תקציב בעזרת אלגוריתם החציון המוכלל
    עם פונקציות פנטום ליניאריות וחיפוש בינארי.
    """
    n = len(citizen_votes)          # מספר אזרחים
    m = len(citizen_votes[0])       # מספר סעיפים
    C = total_budget

    # פונקציות הפנטומים הליניאריות
    def phantom(i: int, t: float) -> float:
        return C * min(1.0, i * t)

    # מחשב את התקציב עבור t נתון
    def budget_for_t(t: float) -> List[float]:
        phantoms = [phantom(i, t) for i in range(1, n)]
        result = []
        for j in range(m):
            votes_j = [citizen_votes[i][j] for i in range(n)]
            all_votes = votes_j + phantoms
            result.append(generalized_median(all_votes))
        return result

    # פונקציה: סכום התקציב עבור t
    def total_for_t(t: float) -> float:
        return sum(budget_for_t(t))

    # חיפוש בינארי על t ב-[0,1]
    low, high = 0.0, 1.0
    while high - low > eps:
        mid = (low + high) / 2
        if total_for_t(mid) < C:
            low = mid
        else:
            high = mid

    # התקציב הסופי
    return budget_for_t((low + high) / 2)


def main():
    total_budget = 100
    citizen_votes = [[100, 0, 0], [0, 0, 100]]
    result = compute_budget(total_budget, citizen_votes)
    print([round(x) for x in result])
    result = compute_budget_no_binary_search(total_budget, citizen_votes)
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