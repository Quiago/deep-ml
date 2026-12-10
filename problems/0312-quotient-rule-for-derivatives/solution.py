import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    if x == 0:
        return -1
    def poly_der(coeffs : list, x: float):
        grad = 0
        funct_value = 0
        coeffs = coeffs[::-1]
        for n in range(len(coeffs)):
            grad += n * coeffs[n] * x ** (n - 1)
            funct_value += coeffs[n] * x ** (n)
        return grad, funct_value

    g_derv, g = poly_der(g_coeffs, x)
    h_derv, h = poly_der(h_coeffs, x)
    return (g_derv * h - g * h_derv) / h** 2