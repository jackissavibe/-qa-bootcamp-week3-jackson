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