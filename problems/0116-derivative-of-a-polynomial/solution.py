def poly_term_derivative(c: float, x: float, n: float) -> float:
    first = n * c
    second = first * (x ** (n-1))

    return second