# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```
# Week 3 – Day 12: SQL Data Quality and Python Basics

## Overview

This day's work focused on strengthening SQL data investigation skills and building foundational Python programming knowledge. It involved practising SQL queries against the shop database, identifying potential data-quality issues, and translating an existing TypeScript profile validator into Python.

## 1. SQL Data Quality

**File:** `sql/data-quality.sql`

Contains SQL queries written to investigate data quality in the shop database.

The exercises covered:
- Selecting and filtering records using `SELECT` and `WHERE`.
- Counting records using `COUNT`.
- Grouping and filtering grouped results using `GROUP BY` and `HAVING`.
- Combining related data using `JOIN`.
- Handling missing values using `NULL` checks.
- Identifying records that violate defined data-quality rules.

The investigation included five data-quality queries and an additional stretch query. Where a check returned no matching rows, its condition was adjusted to verify that the query could identify matching records.

## 2. Python Basics

**Directory:** `python_basics/`

Contains exercises covering fundamental Python concepts:

| File | Description |
|---|---|
| `conditions.py` | Practises conditional statements and decision-making using `if`, `elif` and `else`. |
| `dictionaries.py` | Practises creating, accessing and working with Python dictionaries. |
| `functions.py` | Practises defining functions, passing arguments and returning values. |

These exercises helped build an understanding of Python syntax and basic programming structures.

## 3. Python Profile Validator

**File:** `src/profile_validator.py`

A Python translation of the TypeScript profile validator.

The implementation uses three test users to verify different notification scenarios:

| User | Scenario | Expected result |
|---|---|---|
| Jack | Settings and notifications are present | `True` |
| Mary | Settings are missing | `False` |
| Peter | Settings exist but notifications are missing | `False` |

The `is_notified()` function retrieves notification settings safely using dictionary methods and returns a Boolean result.

### Running the profile validator

From the project root, run:

```bash
python src/profile_validator.py
```

### Expected output

```text
Jack: True
Mary: False
Peter: False
```

## Learning Outcomes

By completing these exercises, I practised:

- Writing SQL queries to investigate data quality.
- Understanding how to interpret query results, including empty result sets.
- Working with conditions, dictionaries and functions in Python.
- Translating TypeScript logic into Python.
- Handling missing dictionary keys and values safely.
- Reviewing AI-generated code suggestions critically and evaluating improvements based on reliability, readability and maintainability.

## Tools and Technologies

- SQL
- SQLite
- Python
- TypeScript (reference implementation)
- Git and GitHub
- Visual Studio Code


# Week 3 Day 13 – Pytest Automated Testing

## 1. Project Overview

This project contains Python automated testing exercises using pytest and the Requests library. The exercises cover pytest fundamentals, profile validation, API testing, cart operations, cart cleanup and shop database data testing using the Practice Software Testing Toolshop application.

## 2. Requirements

- Python 3 installed.
- A virtual environment.
- pytest.
- Requests library.
- Internet connection to access the Toolshop API.

## 3. Installing Dependencies

Activate the virtual environment from the project root:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
pip install pytest requests
```

## 4. Running the Tests

Run all tests:

```powershell
pytest -v
```

The `-v` option displays individual test names and their execution results.

Run a specific test file:

```powershell
pytest tests/test_pytest_basics.py -v
```

```powershell
pytest tests/test_profile_validator.py -v
```

```powershell
pytest tests/test_api.py -v
```

```powershell
pytest tests/test_cart.py -v
```

```powershell
pytest tests/test_shop_data.py -v
```

## 5. Test File Descriptions

| File | Description |
|---|---|
| `test_pytest_basics.py` | Practises pytest fundamentals, including equality and inequality assertions, membership checks, approximate comparisons, exception testing with `pytest.raises`, and parametrized tests. |
| `test_profile_validator.py` | Tests profile validation using different input values to check how the validator handles profile information. |
| `test_api.py` | Contains the first API testing exercise of Day 13. It practises sending API requests and checking the returned responses using pytest. |
| `test_cart.py` | Tests cart creation, retrieving products from the API, adding products to a cart, handling missing quantity validation and verifying cart cleanup. |
| `test_shop_data.py` | Tests shop database data by checking the retrieved shop information against expected conditions. |

## 6. Supporting Files

### `conftest.py`

Contains shared pytest fixtures used by the automated tests. The cart fixture creates a cart before a test runs and uses `yield` to provide the cart ID to the test. Code after `yield` performs cleanup by deleting the cart after the test finishes, including when the test fails.

### `request.py`

Contains a standalone API request script that sends a GET request to:

`https://api.practicesoftwaretesting.com/products`

It uses the Requests library to retrieve the products response and prints the HTTP status code and total number of products returned.

Run the script using:

```powershell
python tests/request.py
```

## 7. Cart Cleanup Verification

The cart tests demonstrate that pytest fixture cleanup executes even when a test fails.

To verify this behaviour, one test was intentionally modified to fail. The cart ID was printed during execution and used to check whether the cart still existed after the failure.

A GET request to the cart endpoint returned `404 Not Found`, confirming that the cleanup code had successfully deleted the cart.

The intentional failure was part of the cleanup verification exercise and was not intended to remain in the final test implementation.

## Running the Test Suites

This project separates the chatbot's regression tests from the experimental tests.

### 1. Regression Tests

The `tests/` directory contains regression tests for the support agent. These tests check whether the agent:
- Produces the expected final response to customer requests.
- Calls the correct tools when handling requests.
- Uses the correct arguments when calling tools.
- Follows the expected behaviour for cancellations, refunds and order-related queries.

Run the regression test suite from the project root:

```bash
pytest
```

Pytest automatically discovers and runs the tests inside `tests/`.

### 2. Experimental Tests

The `experiments/` directory contains today's chatbot rule-checking experiments. These tests evaluate whether the chatbot's responses match expected labels and whether the rule-based checks identify the expected behaviour.

Run the experiments separately using:

```bash
pytest experiments/
```

### Important

- `pytest` runs the regression tests in `tests/`.
- `pytest experiments/` runs the experimental tests in `experiments/`.
- The two commands allow the regression suite and experiments to be executed independently.

## Day 15 Capstone: API and Database Testing

### Selected testing areas

I selected the Toolshop API and Shop Database to test API functionality and database integrity.

### 1. Toolshop API Tests

File: `tests/test_capstone_api.py`

This file contains two tests:

- **Complete cart workflow:** Creates a cart, retrieves an available product, adds the product with a quantity of 2, retrieves the cart, and verifies that the product and quantity were saved correctly.
- **Delete cart:** Creates a cart, deletes it, and verifies that retrieving the deleted cart returns HTTP 404.

Both API tests create their own test data and clean up after execution.

### 2. Shop Database Tests

File: `tests/test_capstone_database.py`

This file contains two read-only database integrity tests:

- **Order-customer relationship:** Checks that every order references an existing customer.
- **Unique customer emails:** Checks that no two customers share the same non-null email address.

### Database findings

Both database tests detected integrity violations in the supplied database:

- Three orders (IDs 1, 24 and 48) reference customer IDs that do not exist (9003, 9002 and 9001).
- Four customer records (IDs 10, 29, 6 and 22) are involved in two duplicate email groups.

### Running the capstone tests

Run the API and database capstone tests using:

```bash
pytest -v tests/test_capstone_api.py tests/test_capstone_database.py
```

The API tests passed during local execution. The database tests failed because they detected the integrity violations described above.

## Day 15 Capstone – Test Suite and Failure Review

### 1. Running the Tests

This project uses `pytest` to execute the automated test suite.

First, activate the virtual environment from the project root:

```powershell
.\venv\Scripts\Activate.ps1
```

Run all tests:

```powershell
pytest -v
```

Run all tests and display the reasons for expected failures:

```powershell
pytest -rx
```

Run an individual test file:

```powershell
pytest -v tests/test_agent.py
pytest -v tests/test_capstone_api.py
pytest -v tests/test_capstone_database.py
```

### 2. Test File Coverage

The `tests/` directory contains the regression tests and capstone tests.

| File | What is tested |
|---|---|
| `test_agent.py` | Tests the support agent through `run_agent()`. It checks the exact tools called and their order, the arguments passed to each tool, the final order statuses, and whether the number of tool calls stays within the expected limit. The test cases cover cancelling order 1001, refunding order 2001, cancelling order 2002, and checking the status of order 1003. |
| `test_api.py` | Contains the existing API regression check. |
| `test_capstone_api.py` | Tests the complete cart workflow: creating a cart, retrieving a product, adding the product with quantity 2, retrieving the cart and checking its product ID and quantity. It also tests deleting a cart and confirming that retrieving the deleted cart returns HTTP 404. |
| `test_capstone_database.py` | Tests two selected database integrity rules. Rule 1 checks that every order references an existing customer. Rule 2 checks that no two customers share a non-NULL email address. |
| `test_cart.py` | Contains the existing cart regression tests. |
| `test_profile_validator.py` | Tests the profile validator against its existing validation cases. |
| `test_pytest_basics.py` | Demonstrates pytest assertions, testing a function that adds numbers, checking that division by zero raises a `ValueError`, and parameterized tests for identifying prime numbers. |
| `test_setup.py` | Checks the existing project test setup. |
| `test_shop_data.py` | Contains the existing shop database regression checks for orders referencing valid customers and customers having unique non-NULL email addresses. |

The chatbot experiment is kept separately in `experiments/test_chatbot_rules.py`, rather than being included in the normal `tests/` regression suite.

### 3. Failure Classification and Actions

The initial full test run collected 41 tests and reported 16 failures. Each failure was reviewed and assigned to one of the required categories.

| Failure | Classification | Evidence and reason | Action taken |
|---|---|---|---|
| `test_is_prime[2-True]` | Mistake in own test/code | The function returned `None` for 2 because `return True` was incorrectly indented inside the loop. | Moved `return True` outside the loop. |
| `test_is_prime[3-True]` | Mistake in own test/code | The same indentation error caused the function to return `None` for 3. | Fixed with the same indentation correction. |
| `test_is_prime[25-False]` | Mistake in own test/code | The function returned `True` after checking only the first possible divisor instead of checking all divisors up to the square root. | Moved `return True` outside the loop. |
| Agent: cancel order 2002 | Known defect in system under test | The agent called `issue_refund` even though the request was to cancel the order. The order changed from `delivered` to `refunded`. | Marked affected tests as strict expected failures. |
| Agent: status of order 1003 | Known defect in system under test | The agent called `cancel_order` during a status enquiry. The order changed from `pending` to `cancelled`. | Marked affected tests as strict expected failures. |
| Agent: refund order 2001 | Known defect in system under test | The expected refund amount was numeric `80.0`, but the observed argument was the string `"80"`. | Marked the affected argument test as a strict expected failure. |
| Database: orders without customers | Known defect in database | The integrity query found three orders referencing nonexistent customer IDs: order 1 → 9003, order 24 → 9002, and order 48 → 9001. | Marked the affected database tests as strict expected failures. |
| Database: duplicate customer emails | Known defect in database | The integrity query found two duplicate email groups involving four customer records: `faraji.bello@example.com` and `neema.achola@example.com`. | Marked the affected database tests as strict expected failures. |

No failing test was deleted or had its assertion weakened.

No failing experiment was identified in `tests/` during this review. The chatbot experiment was already located in `experiments/`.

### 4. Expected Failures and `strict=True`

Known defects in the support agent and shop database are marked using:

```python
@pytest.mark.xfail(
    strict=True,
    reason="Description of the known defect and the evidence used to identify it."
)
```

The `strict=True` setting is important because it makes an unexpected pass (`XPASS`) count as a test failure.

For example, if the agent is corrected and the order 2002 cancellation test starts passing, pytest will report an `XPASS(strict)` failure. This alerts the team that the known-defect marker needs to be reviewed and removed.

Without strict mode, an unexpected pass could go unnoticed, leaving an outdated expected-failure marker in the test suite.

The expected-failure markers do not change the original test assertions. They document known failures while allowing the rest of the suite to run.

### 5. Latest Full Test Execution

Command executed:

```powershell
pytest -rx
```

Environment:
- Python 3.13.0
- pytest 8.4.2
- Windows
- Project virtual environment activated

Observed result:

| Result | Count |
|---|---:|
| Passed | 28 |
| Expected failures | 13 |
| Unexpected failures | 0 |
| Total collected | 41 |

The 13 expected failures are repeated checks of five underlying defect types: three agent defects and two database integrity defects. They do not represent 13 separate underlying defects.

The full suite completed successfully with no unexpected failures.