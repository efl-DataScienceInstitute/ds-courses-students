"""Solutions for the slides "Using LLMs for Coding - Critically".

Each cell (# %%) is labelled with the number of the slide it belongs to.
Run the cells one at a time, e.g. in VS Code, Spyder or PyCharm.
"""

# %%
# Slide 17
# Exercise 1: improve the prompt
bad_prompt = 'write python code for analysing my grades'

# Rewrite the prompt using context, task, constraints,
# example (input/output) and output format
good_prompt = """
Context: I am learning Python. I have a CSV file grades.csv with the
columns student (text) and points (0-100, a few cells are empty).

Task: write ONE function load_points(path) that reads the file and
returns the points as a list of floats, skipping empty cells.

Constraints: use only the csv module from the standard library, no
classes, follow PEP8, at most 15 lines.

Example: a file with the rows (Anna, 71), (Ben, ), (Cem, 48)
should return [71.0, 48.0].

Output: only the function, then explain each line in one sentence.
Ask me if anything is unclear before you write code.
"""

print(good_prompt)


# %%
# Slide 21
# Divide and conquer: write the signature, docstring and tests FIRST.
# Then ask the LLM to implement only this one function.


def count_passed(points, threshold=50):
    """Return how many values in points are >= threshold."""
    return len([p for p in points if p >= threshold])


# Tests written before the implementation
assert count_passed([40, 50, 60]) == 2
assert count_passed([]) == 0
print('All tests passed')


# %%
# Slide 22
# Exercise 2: divide and conquer
# Daily temperatures of a weather station in degrees Celsius.
# None means that the sensor did not send a value that day.
temperatures = [12.5, None, 14.0, 26.3, 27.1, None, 25.4, 19.8,
                28.0, 29.5, 30.1, 22.0, None, 18.4]

# Step 1: sketch a structogram for weather_report() on paper or as bullet points.
# Step 2: implement ONE function at a time, by hand or with an LLM.
#         Prompt template:
#         "Implement this Python function. Use only the standard
#          library and no classes. Keep it short and explain each line.
#          <paste the def line and docstring here>"
# Step 3: run the test cell below after each function.


def clean_values(values):
    """Return a new list without the None entries of values."""
    return [v for v in values if v is not None]


def mean_value(values):
    """Return the mean of values rounded to 1 decimal.

    Return None if values is empty.
    """
    if not values:
        return None
    return round(sum(values) / len(values), 1)


def count_hot_days(values, threshold=25):
    """Return how many values are greater than threshold."""
    return len([v for v in values if v > threshold])


def longest_streak(values, threshold=25):
    """Return the length of the longest run of consecutive values
    greater than threshold. A None value breaks the run.
    """
    longest = 0
    current = 0
    for v in values:
        if v is not None and v > threshold:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest


def weather_report(values):
    """Return a dict with the mean, the number of hot days and the
    longest hot streak of values.
    """
    cleaned = clean_values(values)
    return {
        'mean': mean_value(cleaned),
        'hot_days': count_hot_days(cleaned),
        # Use the raw values here: missing days must break the streak
        'longest_streak': longest_streak(values),
    }


# %%
# Slide 22
# Tests for exercise 2: do not change, just run them
assert clean_values([1, None, 2]) == [1, 2]
assert mean_value([1, 2, 4]) == 2.3
assert mean_value([]) is None
assert count_hot_days([20, 25, 26, 30]) == 2
assert longest_streak([26, 27, 20, 26, 27, 28]) == 3
assert longest_streak([30, None, 30]) == 1
assert longest_streak([]) == 0
assert weather_report(temperatures) == {
    'mean': 23.0, 'hot_days': 6, 'longest_streak': 3,
}
print('All tests passed')


# %%
# Slide 25
# Debugging yourself: test with inputs you can compute in your head


def percentage(part, total):
    """Return part as a percentage of total."""
    return part / total * 100


assert percentage(1, 4) == 25
assert percentage(3, 3) == 100
print('All tests passed')


# %%
# Slide 26
# Exercise 3: find the planted bugs
# An LLM generated the functions below for a grade report.
# They run without errors, but three of them contain a bug.
# The fixes are marked with "Bug".


def median(values):
    """Return the median of a list of numbers."""
    # Bug 1: the values must be sorted first
    values = sorted(values)
    middle = len(values) // 2
    if len(values) % 2 == 0:
        return (values[middle - 1] + values[middle]) / 2
    return values[middle]


def pass_rate(points, threshold=50):
    """Return the share of points >= threshold in percent."""
    passed = 0
    for p in points:
        # Bug 2: > excluded students with exactly 50 points
        if p >= threshold:
            passed += 1
    return passed / len(points) * 100


def grade(points):
    """Return the grade for the given points.

    >= 90: 1, >= 80: 2, >= 65: 3, >= 50: 4, below 50: 5
    """
    # Bug 3: the conditions were in the wrong order. 95 >= 50 is True,
    # so the first branch returned 4 for every passing student.
    # Check from the highest boundary down.
    if points >= 90:
        return 1
    elif points >= 80:
        return 2
    elif points >= 65:
        return 3
    elif points >= 50:
        return 4
    else:
        return 5


# Bonus (advanced): this one has a less obvious bug.
# Call it twice with different students and look at the result.
# The default dict is created only ONCE, when the function is defined,
# so every call without a register keeps adding to the same dict.
def add_student(name, points, register=None):
    """Return a new register with the student added."""
    if register is None:
        register = {}
    register[name] = points
    return register


print(add_student('Anna', 71))  # {'Anna': 71}
print(add_student('Ben', 48))   # {'Ben': 48}, not both students


# %%
# Slide 26
# Step 1: compute the expected results by hand and write tests
assert median([3, 1, 2]) == 2
assert median([4, 1, 3, 2]) == 2.5
assert pass_rate([50, 40]) == 50
assert grade(95) == 1
assert grade(70) == 3
assert grade(30) == 5
print('All tests passed')

# Step 2: fix the bugs in the cell above until all tests pass.
# Step 3: give the original code to an LLM with a good debugging prompt:
#         "These functions should <what they should do>.
#          Test <test> fails: expected <expected>, got <actual>.
#          Explain the cause. Do not rewrite the code."
#         Did it find all bugs? Did it change anything else?

# %%
