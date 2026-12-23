# Archivo: meridian/core.py
import numpy as np

def calculate_meridian(increments):
    """
    Calculates the Meridian (M) and Complexity (C) of a sequence of increments.
    
    Args:
        increments (array-like): A 1D array of positive values (e.g., absolute differences).
        
    Returns:
        tuple: (Meridian_score, Complexity_score)
    """
    N = len(increments)
    if N < 2:
        return 0.5, 0.5
    
    # Ensure strict positivity for numerical stability
    inc_pos = np.maximum(increments, 1e-9)
    
    # 1. Accumulated Mass
    A = np.cumsum(inc_pos)
    
    # 2. Accumulated Inertia (D) and Remaining Inertia (I)
    D = np.cumsum(A)
    I = np.array([np.sum(A[k:]) for k in range(N)])
    
    # 3. Find the topological crossing point (k*)
    cruces = np.where(D >= I)[0]
    k_star = cruces[0] if len(cruces) > 0 else N - 1
    
    # 4. Calculate final metrics
    M = A[k_star] / A[-1]
    C = (k_star + 1) / N
    
    return float(M), float(C)