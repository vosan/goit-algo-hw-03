import turtle


def koch_line(t, length, level):
    """
    Draw a single Koch line segment using recursion.
    """
    if level == 0:
        t.forward(length)
    else:
        length /= 3
        koch_line(t, length, level - 1)
        t.left(60)
        koch_line(t, length, level - 1)
        t.right(120)
        koch_line(t, length, level - 1)
        t.left(60)
        koch_line(t, length, level - 1)


def koch_snowflake(level, size=300):
    """
    Draws the entire Koch snowflake: 3 Koch curves forming a triangle.
    """
    screen = turtle.Screen()
    screen.title(f"Koch Snowflake — level {level}")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    for _ in range(3):
        koch_line(t, size, level)
        t.right(120)

    turtle.done()


if __name__ == "__main__":
    try:
        recursion_level = int(input("Enter recursion level (0–6 recommended): "))
        if recursion_level < 0:
            raise ValueError("Recursion level must be non-negative.")
        koch_snowflake(recursion_level)
    except ValueError as e:
        print("Invalid input:", e)
