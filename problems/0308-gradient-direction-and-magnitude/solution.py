import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    array = np.array(gradient)
    norm = np.linalg.norm(array, ord=2)
    direction = array/ norm
    return  {'magnitude': norm, 'direction': np.zeros(array.shape), 'descent_direction': np.zeros(array.shape)} if norm == 0 else {'magnitude': norm, 'direction': list(direction), 'descent_direction': list(direction * -1)}