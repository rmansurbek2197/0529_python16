import math

class AdvancedGeometryCalculator:
    def __init__(self):
        self.choices = {
            1: self.calculate_circumference,
            2: self.calculate_area,
            3: self.calculate_volume,
            4: self.calculate_surface_area,
            5: self.calculate_distance,
            6: self.calculate_midpoint
        }

    def calculate_circumference(self):
        radius = float(input("Enter the radius: "))
        return 2 * math.pi * radius

    def calculate_area(self):
        radius = float(input("Enter the radius: "))
        return math.pi * radius ** 2

    def calculate_volume(self):
        radius = float(input("Enter the radius: "))
        height = float(input("Enter the height: "))
        return math.pi * radius ** 2 * height

    def calculate_surface_area(self):
        radius = float(input("Enter the radius: "))
        height = float(input("Enter the height: "))
        return 2 * math.pi * radius * (radius + height)

    def calculate_distance(self):
        x1, y1 = map(float, input("Enter the coordinates of the first point (x, y): ").split())
        x2, y2 = map(float, input("Enter the coordinates of the second point (x, y): ").split())
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    def calculate_midpoint(self):
        x1, y1 = map(float, input("Enter the coordinates of the first point (x, y): ").split())
        x2, y2 = map(float, input("Enter the coordinates of the second point (x, y): ").split())
        return ((x1 + x2) / 2, (y1 + y2) / 2)

    def run(self):
        while True:
            print("1. Calculate circumference")
            print("2. Calculate area")
            print("3. Calculate volume")
            print("4. Calculate surface area")
            print("5. Calculate distance")
            print("6. Calculate midpoint")
            print("7. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 7:
                break
            elif choice in self.choices:
                print(self.choices[choice]())
            else:
                print("Invalid choice")

if __name__ == "__main__":
    calculator = AdvancedGeometryCalculator()
    calculator.run()