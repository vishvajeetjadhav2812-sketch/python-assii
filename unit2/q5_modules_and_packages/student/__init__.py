"""Package initializer exposing student details and result functions."""

from .details import format_student_details
from .results import calculate_grade

__all__ = ["format_student_details", "calculate_grade"]
