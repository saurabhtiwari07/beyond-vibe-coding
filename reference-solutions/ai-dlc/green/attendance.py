def eligible(attended: int, total: int) -> bool:
    """Determine eligibility under a fictional workshop policy.

    Args:
        attended: Number of classes attended.
        total: Total number of classes.

    Returns:
        True if eligible, False otherwise.

    Raises:
        ValueError: If class counts are invalid.
    """
    # FR2.1, FR2.4: Reject bool (int subclass) and non-int types
    if type(attended) is not int or type(total) is not int:
        raise ValueError("Both attended and total must be integers")
    
    # FR2.2: total must be positive
    if total <= 0:
        raise ValueError("Total must be greater than zero")
    
    # FR2.3: attended must be non-negative
    if attended < 0:
        raise ValueError("Attended must be non-negative")
    
    # FR2.3: attended cannot exceed total
    if attended > total:
        raise ValueError("Attended cannot exceed total")
    
    # FR1.2, FR1.3, FR1.4, FR1.5: return True if >= 75%, False otherwise
    # Use integer multiplication to avoid floating-point precision issues
    return 4 * attended >= 3 * total