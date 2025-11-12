import time
from statistics import mean, median, mode

def calculate_statistics(numbers):
    numbers.sort()
    avg = mean(numbers)
    med = median(numbers)
    try:
        mod = mode(numbers)
    except:
        mod = "No unique mode"
    rng = max(numbers) - min(numbers)
    return avg, med, mod, rng

def main():
    print("Basic Statistics Calculator")
    print("===========================")
    data = input("Enter numbers separated by spaces: ").split()

    try:
        numbers = [float(x) for x in data]
    except ValueError:
        print("Invalid input. Please enter only numbers.")
        return

    print("\nCalculating statistics...\n")
    time.sleep(1)

    avg, med, mod, rng = calculate_statistics(numbers)

    print(f"Numbers: {numbers}")
    print(f"Mean   : {avg}")
    print(f"Median : {med}")
    print(f"Mode   : {mod}")
    print(f"Range  : {rng}")

if __name__ == "__main__":
    main()