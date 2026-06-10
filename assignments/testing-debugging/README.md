# 📘 Assignment: Testing and Debugging in Python

## 🎯 Objective

Learn to write unit tests and debug Python code systematically using pytest and assertions. You'll develop testing skills to verify your code works correctly, catch bugs early, and ensure reliability—essential practices before deploying applications to production.

## 📝 Tasks

### 🛠️ Write Unit Tests with Pytest

#### Description
Create unit tests for a Calculator module using pytest. You'll learn how to organize tests, run them, and understand test output.

#### Requirements
Completed program should:

- Import pytest and the calculator module
- Write at least 5 test functions covering different calculator operations
- Use assert statements to verify expected vs actual results
- Run tests from the command line using `pytest`
- Achieve at least 80% test coverage of the calculator module


### 🛠️ Test Edge Cases and Error Handling

#### Description
Write tests that verify the calculator handles edge cases and errors gracefully. This ensures your code is robust and production-ready.

#### Requirements
Completed program should:

- Test division by zero (should raise an exception)
- Test operations with negative numbers
- Test operations with zero
- Test operations with large numbers
- Use `pytest.raises()` to verify exceptions are raised when expected


### 🛠️ Debug and Fix Code Using Tests

#### Description
Use a test suite to identify bugs in broken calculator code and fix them systematically.

#### Requirements
Completed program should:

- Run the provided test suite against broken calculator code
- Identify which tests fail and read error messages
- Fix the bugs in the calculator code one by one
- Re-run tests after each fix to verify the solution
- Document at least 2 bugs found and how they were fixed
