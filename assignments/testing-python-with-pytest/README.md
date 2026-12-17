# 📘 Assignment: Testing Python Programs with pytest

## 🎯 Objective

Learn to write and run automated tests for Python functions using pytest. Check expected results, test different inputs, and verify how the program handles errors.

## 📝 Tasks

### 🛠️ Write Your First Tests

#### Description
Create a `test_calculator.py` file and write tests for the provided calculator functions.

#### Requirements
Completed program should:

- Import the `add` and `divide` functions from `calculator.py`
- Use `assert` to check that adding two numbers returns the expected result
- Use `assert` to check that dividing two numbers returns the expected result

### 🛠️ Test Different Inputs and Errors

#### Description
Expand your tests to cover more than one kind of input and confirm that division by zero is handled as expected.

#### Requirements
Completed program should:

- Test addition with positive and negative numbers
- Test division with at least two valid pairs of numbers
- Use `pytest.raises(ValueError)` to check division by zero

### 🛠️ Run the Test Suite

#### Description
Install pytest, run your tests, and use the test results to correct any failed expectations.

#### Requirements
Completed program should:

- Install the packages listed in `requirements.txt`
- Run the tests with `pytest`
- Confirm all tests pass and explain what a failing test indicates
