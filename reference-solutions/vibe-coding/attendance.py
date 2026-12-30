def eligible(attended, total):
    """
    Determine whether a student is eligible to appear in an examination.
    
    Args:
        attended (int): Number of classes attended by the student
        total (int): Total number of classes
    
    Returns:
        bool: True if student has at least 75% attendance, False otherwise
    """
    if total == 0:
        return False
    
    attendance_percentage = (attended / total) * 100
    return attendance_percentage >= 75
