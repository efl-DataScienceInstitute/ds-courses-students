"""Code skeleton for the slides "Using LLMs for Coding - Critically".

Each cell (# %%) is labelled with the number of the slide it belongs to.
Replace every ___ with your own code (or text), then run the cell.
"""

# %%
# Slide 17
# Exercise 1: improve the prompt
bad_prompt = 'write python code for analysing my grades'

# Rewrite the prompt using context, task, constraints,
# example (input/output) and output format
good_prompt = """
___
"""

print(good_prompt)


# %%
# Slide 21
# Divide and conquer: write the signature, docstring and tests FIRST.
# Then ask the LLM to implement only this one function.

def count_passed(points, threshold=50):
    """Return how many values in points are >= threshold."""
    ___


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

# Step 1: implement ONE function at a time, by hand or with an LLM.
#         Prompt template:
#         "Implement this Python function. Use only the standard
#          library and no classes. Keep it short and explain each line.
#          <paste the def line and docstring here>"
# Step 3: run the test cell below after each function.


def clean_values(values):
    """Return a new list without the None entries of values."""
    ___


def mean_value(values):
    """Return the mean of values rounded to 1 decimal.

    Return None if values is empty.
    """
    ___


def count_hot_days(values, threshold=25):
    """Return how many values are greater than threshold."""
    ___


def longest_streak(values, threshold=25):
    """Return the length of the longest run of consecutive values
    greater than threshold. A None value breaks the run.
    """
    ___


def weather_report(values):
    """Return a dict with the mean, the number of hot days and the
    longest hot streak of values.
    """
    cleaned = ___
    return {
        'mean': ___,
        'hot_days': ___,
        'longest_streak': ___,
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


assert percentage(1, 4) == ___
assert percentage(3, 3) == ___
print('All tests passed')


# %%
# Slide 26
# Exercise 3: find the planted bugs
# An LLM generated the functions below for a grade report.
# They run without errors, but three of them contain a bug.


def median(values):
    """Return the median of a list of numbers."""
    middle = len(values) // 2
    if len(values) % 2 == 0:
        return (values[middle - 1] + values[middle]) / 2
    return values[middle]


def pass_rate(points, threshold=50):
    """Return the share of points >= threshold in percent."""
    passed = 0
    for p in points:
        if p > threshold:
            passed += 1
    return passed / len(points) * 100


def grade(points):
    """Return the grade for the given points.

    >= 90: 1, >= 80: 2, >= 65: 3, >= 50: 4, below 50: 5
    """
    if points >= 50:
        return 4
    elif points >= 65:
        return 3
    elif points >= 80:
        return 2
    elif points >= 90:
        return 1
    else:
        return 5


# Bonus (advanced): this one has a less obvious bug.
# Call it twice with different students and look at the result.
def add_student(name, points, register={}):
    """Return a new register with the student added."""
    register[name] = points
    return register


# %%
# Slide 26
# Step 1: compute the expected results by hand and write tests
assert median([3, 1, 2]) == ___
assert median([4, 1, 3, 2]) == ___
assert pass_rate([50, 40]) == ___
assert grade(95) == ___
assert grade(70) == ___
assert grade(30) == ___
print('All tests passed')

# Step 2: fix the bugs in the cell above until all tests pass.
# Step 3: give the original code to an LLM with a good debugging prompt:
#         "These functions should <what they should do>.
#          Test <test> fails: expected <expected>, got <actual>.
#          Explain the cause. Do not rewrite the code."
#         Did it find all bugs? Did it change anything else?
