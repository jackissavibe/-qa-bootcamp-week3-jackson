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