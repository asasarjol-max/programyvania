from decorators import double_string


@double_string
def say_hello():
    """Повертає слово 'привіт'."""
    return "привіт"


@double_string
def greet(name):
    """Повертає привітання з імʼям."""
    return f"Привіт, {name}! "


@double_string
def get_number(x):
    """Повертає не рядок, тому результат не змінюється."""
    return x * 2


if __name__ == "__main__":
    print(say_hello())
    # привітпривіт

    print(greet("Олександр"))
    # Привіт, Олександр! Привіт, Олександр!

    print(get_number(7))
    # 14