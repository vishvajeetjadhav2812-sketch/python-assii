"""Student results module inside student package."""


def calculate_grade(percentage):
    if percentage >= 75:
        return "Distinction"
    elif percentage >= 60:
        return "First Class"
    elif percentage >= 50:
        return "Second Class"
    elif percentage >= 35:
        return "Pass"
    return "Fail"
