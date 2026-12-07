from functools import wraps


def double_string(func):
    """Дублює рядок, повернутий функцією, двічі."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str):
            return result * 2
        return result
    return wrapper