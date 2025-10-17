class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * self.width + 2 * self.height

    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** 0.5

    def get_picture(self):
        # Convert float dimensions to int for drawing
        w = int(self.width)
        h = int(self.height)
        if w > 50 or h > 50:
            return "Too big for picture."
        picture = ""
        for _ in range(h):
            picture += "*" * w + "\n"
        return picture

    def get_amount_inside(self, shape):
        return int(self.width // shape.width) * int(self.height // shape.height)


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def __str__(self):
        return f"Square(side={self.width})"

    def set_side(self, side):
        self.width = side
        self.height = side

    def set_width(self, width):
        self.set_side(width)

    def set_height(self, height):
        self.set_side(height)


def main():
    print("Shape Creator — Powered by Python")
    print("-------------------------------------")

    # Input
    try:
        width = float(input("Enter width: "))
        height_input = input("Enter height (press Enter if same as width): ")
        height = width if height_input.strip() == "" else float(height_input)
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return

    # Decide shape
    if width == height:
        shape = Square(width)
        print(f"\n Created a {shape}")
    else:
        shape = Rectangle(width, height)
        print(f"\n Created a {shape}")

    # Display properties
    print(f"Area: {shape.get_area():.2f}")
    print(f"Perimeter: {shape.get_perimeter():.2f}")
    print(f"Diagonal: {shape.get_diagonal():.2f}")
    print("\nPicture:\n" + shape.get_picture())


if __name__ == "__main__":
    main()
