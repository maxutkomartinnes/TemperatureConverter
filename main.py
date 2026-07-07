from converter import celsius_to_fahrenheit

def main():
    try:
        celsius = float(input("Введіть температуру в градусах Цельсія: "))
        fahrenheit = celsius_to_fahrenheit(celsius)
        print(f"{celsius}°C дорівнює {fahrenheit:.2f}°F")
    except ValueError:
        print("Будь ласка, введіть коректне число.")

if __name__ == "__main__":
    main()