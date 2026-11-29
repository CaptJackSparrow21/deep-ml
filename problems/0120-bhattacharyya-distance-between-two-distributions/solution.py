import numpy as np
import math

def bhattacharyya_distance(p: list[float], q: list[float]) -> float:
    if not p or not q or len(p) != len(q) :
        return 0.0

    bc = sum(math.sqrt(a * b) for a, b, in zip(p, q))

    return round(-math.log(bc), 4)