def total_marks(m1, m2, m3):
    return m1 + m2 + m3

def average_marks(m1, m2, m3):
    return (m1 + m2 + m3) / 3

def calculate_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    return "C"

def highest_mark(m1, m2, m3):
    return max(m1, m2, m3)

def is_pass(avg):
    return avg >= 40
