from typing import List

def generalized_median(values: List[float]) -> float:
    values = sorted(values)
    return values[(len(values) - 1) // 2]


def compute_budget_no_binary_search(
    total_budget: float,
    citizen_votes: List[List[float]]
) -> List[float]:

    n = len(citizen_votes)
    m = len(citizen_votes[0])
    C = total_budget

    critical_ts = {0.0, 1.0}
    for i in range(1, n):
        for a in range(n):
            for j in range(m):
                v = citizen_votes[a][j]
                if v > 0:
                    t = v / (C * i)
                    if 0 < t < 1:
                        critical_ts.add(t)

    ts = sorted(critical_ts)

    def phantom(i: int, t: float) -> float:
        return C * min(1.0, i * t)

    def budget(t: float) -> List[float]:
        phantoms = [phantom(i, t) for i in range(1, n)]
        result = []
        for j in range(m):
            votes = [citizen_votes[a][j] for a in range(n)]
            result.append(generalized_median(votes + phantoms))
        return result

    def total(t: float) -> float:
        return sum(budget(t))

    for i in range(len(ts) - 1):
        t0, t1 = ts[i], ts[i + 1]
        s0, s1 = total(t0), total(t1)

        if abs(s0 - C) < 1e-9:
            return budget(t0)
        if abs(s1 - C) < 1e-9:
            return budget(t1)

        if s0 < C < s1:
            # סכום ליניארי → פתרון מדויק
            alpha = (s1 - s0) / (t1 - t0)
            t_star = t0 + (C - s0) / alpha
            return budget(t_star)

    raise RuntimeError("לא נמצא פתרון – סתירה לתיאוריה")




def main():
    total_budget = 100
    citizen_votes = [[100, 0, 0], [0, 0, 100]]
    result = compute_budget_no_binary_search(total_budget, citizen_votes)
    print([round(x) for x in result])

if __name__ == "__main__":
    main()