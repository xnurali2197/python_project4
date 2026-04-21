class OdiousNumber:
    def __init__(self, n):
        self.n = n

    def calculate(self):
        if self.n < 0:
            return "Invalid input"
        elif self.n == 0:
            return 0
        else:
            return self._calculate(self.n)

    def _calculate(self, n):
        if n == 1:
            return 1
        elif n % 2 == 0:
            return self._calculate(n // 2)
        else:
            return self._calculate((n - 1) // 2) + 1

class Method:
    def __init__(self):
        self.odious_numbers = []

    def calculate_and_store(self):
        for i in range(1, 101):
            odious_number = OdiousNumber(i)
            self.odious_numbers.append(odious_number.calculate())

    def find_max(self):
        return max(self.odious_numbers)

    def find_min(self):
        return min(self.odious_numbers)

    def find_average(self):
        return sum(self.odious_numbers) / len(self.odious_numbers)

    def filter(self, threshold):
        return [num for num in self.odious_numbers if num > threshold]

    def sort(self):
        return sorted(self.odious_numbers)

def main():
    method = Method()
    method.calculate_and_store()
    print("Max:", method.find_max())
    print("Min:", method.find_min())
    print("Average:", method.find_average())
    print("Filter:", method.filter(5))
    print("Sort:", method.sort())

if __name__ == "__main__":
    main()