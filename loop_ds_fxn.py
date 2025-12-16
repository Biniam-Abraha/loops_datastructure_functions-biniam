# Python Practice Sheet – Loops, Data Structures & Functions (Tasks 1–20)


# TASK 1 – Function Basics
def greet_user(name):
    print(f"Hello, {name}! Welcome!")


def task1_greet_user():
    greet_user("Million")


# TASK 2 – Function Return
def add_numbers(a, b):
    return a + b


def task2_add_numbers():
    result = add_numbers(5, 7)
    print("Sum:", result)


# TASK 3 – While Loop Function
def print_1_to_n(n):
    i = 1
    while i <= n:
        print(i)
        i += 1


def task3_print_1_to_n():
    print_1_to_n(10)


# TASK 4 – For Loop Function
def print_even_1_to_50():
    for num in range(1, 51):
        if num % 2 == 0:
            print(num)


def task4_print_even_1_to_50():
    print_even_1_to_50()


# TASK 5 – Condition Function
def is_adult(age):
    # Returns True if adult, else False
    return age >= 18


def task5_adult_or_minor():
    age = 17
    if is_adult(age):
        print("adult")
    else:
        print("minor")


# TASK 6 – List Processing
def sum_greater_than_10(numbers):
    total = 0
    for x in numbers:
        if x > 10:
            total += x
    return total


def task6_sum_greater_than_10():
    nums = [5, 11, 20, 3, 10, 12]
    print("Sum > 10:", sum_greater_than_10(nums))


# TASK 7 – List Comprehension
def squares_1_to_n(n):
    return [i * i for i in range(1, n + 1)]


def task7_squares_1_to_n():
    print(squares_1_to_n(8))


# TASK 8 – Nested Loop
def print_star_square(n):
    for _ in range(n):
        line = ""
        for _ in range(n):
            line += "*"
        print(line)


def task8_print_star_square():
    print_star_square(5)


# TASK 9 – Matrix Function
def build_3x3_matrix(value):
    matrix = []
    for _ in range(3):
        row = []
        for _ in range(3):
            row.append(value)
        matrix.append(row)
    return matrix


def task9_build_3x3_matrix():
    matrix = build_3x3_matrix("X")
    print("3x3 matrix:", matrix)


# TASK 10 – String Loop
def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for ch in text.lower():
        if ch in vowels:
            count += 1
    return count


def task10_count_vowels():
    text = "Develhope"
    print("Vowels count:", count_vowels(text))


# TASK 11 – Dictionary Builder
def words_to_length_dict(words):
    result = {}
    for w in words:
        result[w] = len(w)
    return result


def task11_words_to_length_dict():
    words = ["data", "ai", "analytics"]
    print(words_to_length_dict(words))


# TASK 12 – Dictionary Filter
def filter_values_gt_50(d):
    filtered = {}
    for k, v in d.items():
        if v > 50:
            filtered[k] = v
    return filtered


def task12_filter_values_gt_50():
    d = {"a": 10, "b": 60, "c": 51, "d": 50}
    print(filter_values_gt_50(d))


# TASK 13 – Algorithm (max without max())
def find_max_without_max(numbers):
    if len(numbers) == 0:
        return None

    current_max = numbers[0]
    for x in numbers[1:]:
        if x > current_max:
            current_max = x
    return current_max


def task13_find_max_without_max():
    nums = [3, 9, 2, 15, 7]
    print("Max:", find_max_without_max(nums))


# TASK 14 – User Input Loop (REAL INPUT)
def ask_numbers_until_0_total():
    total = 0.0
    while True:
        user_input = input("Enter a number (0 to stop): ").strip()

        try:
            num = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue

        if num == 0:
            break

        total += num

    return total


def task14_ask_numbers_until_0_total():
    total = ask_numbers_until_0_total()
    print("Total:", total)


# TASK 15 – Mixed Challenge
def min_max_avg(numbers):
    if len(numbers) == 0:
        return None, None, None

    min_val = numbers[0]
    max_val = numbers[0]
    total = 0

    for x in numbers:
        total += x
        if x < min_val:
            min_val = x
        if x > max_val:
            max_val = x

    avg = total / len(numbers)
    return min_val, max_val, avg


def task15_min_max_avg():
    nums = [10, 20, 30, 40]
    mn, mx, avg = min_max_avg(nums)
    print("Min:", mn)
    print("Max:", mx)
    print("Average:", avg)


# TASK 16 – Nested Lists
def print_values_from_list_of_lists(list_of_lists):
    for inner in list_of_lists:
        for value in inner:
            print(value)


def task16_print_values_from_list_of_lists():
    nested = [[1, 2], [3, 4, 5]]
    print_values_from_list_of_lists(nested)


# TASK 17 – List Filter
def only_odds(numbers):
    result = []
    for x in numbers:
        if x % 2 != 0:
            result.append(x)
    return result


def task17_only_odds():
    nums = [1, 2, 3, 4, 5, 6, 7]
    print("Odds:", only_odds(nums))


# TASK 18 – Pattern
def print_triangle(height):
    for row in range(1, height + 1):
        print("*" * row)


def task18_print_triangle():
    print_triangle(5)


# TASK 19 – Dictionary Loop
def print_key_arrow_value(d):
    for k, v in d.items():
        print(f"{k} -> {v}")


def task19_print_key_arrow_value():
    info = {"name": "Biniam", "course": "Data and AI Analytics"}
    print_key_arrow_value(info)


# TASK 20 – Mini Project (3 functions)
def add_student_score(students, name, score):
    students[name] = score


def get_student_score(students, name):
    return students.get(name)


def class_average(students):
    if len(students) == 0:
        return None

    total = 0
    for score in students.values():
        total += score
    return total / len(students)


def task20_student_scores_mini_project():
    students = {}

    add_student_score(students, "Alice", 90)
    add_student_score(students, "Bob", 75)
    add_student_score(students, "Sara", 84)

    print("All students:", students)
    print("Alice score:", get_student_score(students, "Alice"))
    print("Class average:", class_average(students))


# ========== CHOOSE WHICH TASK TO RUN ==========
if __name__ == "__main__":

    # task1_greet_user()
    # task2_add_numbers()
    # task3_print_1_to_n()
    # task4_print_even_1_to_50()
    # task5_adult_or_minor()
    # task6_sum_greater_than_10()
    # task7_squares_1_to_n()
    # task8_print_star_square()
    # task9_build_3x3_matrix()
    # task10_count_vowels()
    # task11_words_to_length_dict()
    # task12_filter_values_gt_50()
    # task13_find_max_without_max()
    # task14_ask_numbers_until_0_total()
    # task15_min_max_avg()
    # task16_print_values_from_list_of_lists()
    # task17_only_odds()
    # task18_print_triangle()
    # task19_print_key_arrow_value()
    task20_student_scores_mini_project()

    pass
