import math

class line_integral:
    def __init__(self, function, start, end, step):
        self.function = function
        self.a = start
        self.b = end
        self.step = step
    def num_sequence(self):
        max_decimal_places = max(len(str(self.a).split('.')[1]) if '.' in str(self.a) else 0,
                                len(str(self.b).split('.')[1]) if '.' in str(self.b) else 0,
                                len(str(self.step).split('.')[1]) if '.' in str(self.step) else 0
        )
        n = 10 ** max_decimal_places
        num_of_elements = 0
        seq = []
        for i in range(int(self.a * n), int(self.b * n) + 1, int(self.step * n)):
            seq.append(round(i / n, max_decimal_places))
            num_of_elements += 1
        return seq
    def f_seq(self):
        f_seq = []
        for x in self.num_sequence():
            f_seq.append(eval(self.function))
        return f_seq
    def line_segments(self):
        segments = []
        for i in range(len(self.f_seq()) - 1):
            segments.append(math.hypot(self.f_seq()[i + 1] - self.f_seq()[i], self.step))
        return segments
    def calculate(self):
        total_length = 0
        for segment in self.line_segments():
            total_length += segment
        return total_length
function = input("Enter a function of x (e.g., math.sin(x)): ")
start = float(input("Enter the start value: "))
end = float(input("Enter the end value: "))
step = float(input("Enter the step size: "))
print("Calculating the line integral...")
line_integral_calculator = line_integral(function, start, end, step)
lines = len(line_integral_calculator.line_segments())
print("The number of line segments is:", lines)
print("The length of the curve is approximately:", line_integral_calculator.calculate())