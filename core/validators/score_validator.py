from django.core.exceptions import ValidationError


def validate_score(value):
    
    if value < 0:
        raise ValidationError(
            "Score cannot be below 0"
        )
    
    if value > 1:
        raise ValidationError(
            "Score cannot exceed 1"
        )