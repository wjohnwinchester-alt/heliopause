import json
from decimal import Decimal


def choose(lean, reply, options, top):
    marks = json.loads(reply, parse_float=Decimal)["penalties"]
    allowed = [a for a in options if a <= top]
    if not allowed or not isinstance(marks, dict):
        raise ValueError("Invalid pitch_view options")
    scores = {}
    for k, a in zip("ABCD", options):
        if a > top:
            continue
        row = marks.get(k)
        if not isinstance(row, dict) or any(v not in row for v in lean.VIEWS):
            raise ValueError("Missing pitch_view key")
        vals = tuple(row[v] for v in lean.VIEWS)
        if any(
            type(x) not in (int, Decimal)
            or (isinstance(x, Decimal) and not x.is_finite())
            or not 0 <= x <= 10
            for x in vals
        ):
            raise ValueError("Out-of-range pitch_view score")
        scores[a] = vals
    totals = {a: sum(scores[a]) for a in scores}
    best_sum = min(totals.values())
    near = sorted(a for a, t in totals.items() if t - best_sum <= Decimal("0.6"))
    best = min(near, key=lambda a: (totals[a], a))
    for cand in near:
        if cand == best:
            continue
        net_views = sum(
            1 if cv < bv else -1 if cv > bv else 0
            for bv, cv in zip(scores[best], scores[cand])
        )
        if net_views >= 2 or (net_views == 1 and totals[cand] - totals[best] <= Decimal("0.35")):
            best = cand
    return best
