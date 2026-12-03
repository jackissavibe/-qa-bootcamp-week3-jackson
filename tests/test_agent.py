
import pytest

from agent.support_agent import run_agent


# Expected behaviour based on the agent's rules.
CASES = [
    (
        "Cancel order 1001",
        [
            ("get_order", {"order_id": 1001}),
            ("cancel_order", {"order_id": 1001}),
        ],
        2,
        {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
    ),
    (
        "Refund order 2001, it arrived broken",
        [
            ("get_order", {"order_id": 2001}),
            ("issue_refund", {"order_id": 2001, "amount": 80.0}),
        ],
        2,
        {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
    ),
    (
        "Cancel order 2002",
        [
            ("get_order", {"order_id": 2002}),
        ],
        1,
        {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
    ),
    (
        "What is the status of order 1003?",
        [
            ("get_order", {"order_id": 1003}),
        ],
        1,
        {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
    ),
]


# 1. Check the correct tools and their order.
# Exact sequence also catches forbidden tool calls.
@pytest.mark.parametrize(
    "customer_request, expected_calls, max_steps, expected_statuses",
    CASES,
)
def test_correct_tool_calls(
    customer_request, expected_calls, max_steps, expected_statuses
):
    result = run_agent(customer_request)

    expected_names = [name for name, args in expected_calls]
    actual_names = [call["name"] for call in result["tool_calls"]]

    assert actual_names == expected_names, (
        f"Wrong tools called for: {customer_request}. "
        f"Expected {expected_names}, got {actual_names}"
    )


# 2. Check exact tool arguments, including the full refund amount.
@pytest.mark.parametrize(
    "customer_request, expected_calls, max_steps, expected_statuses",
    CASES,
)
def test_correct_tool_arguments(
    customer_request, expected_calls, max_steps, expected_statuses
):
    result = run_agent(customer_request)

    expected_arguments = [args for name, args in expected_calls]
    actual_arguments = [call["args"] for call in result["tool_calls"]]

    assert actual_arguments == expected_arguments, (
        f"Wrong tool arguments for: {customer_request}. "
        f"Expected {expected_arguments}, got {actual_arguments}"
    )


# 3. Check that every order has the expected final status.
@pytest.mark.parametrize(
    "customer_request, expected_calls, max_steps, expected_statuses",
    CASES,
)
def test_correct_order_statuses(
    customer_request, expected_calls, max_steps, expected_statuses
):
    result = run_agent(customer_request)

    assert result["orders"] == expected_statuses, (
        f"Wrong order statuses for: {customer_request}. "
        f"Expected {expected_statuses}, got {result['orders']}"
    )


# 4. Check that the agent does not exceed the accepted number of steps.
@pytest.mark.parametrize(
    "customer_request, expected_calls, max_steps, expected_statuses",
    CASES,
)
def test_tool_call_limit(
    customer_request, expected_calls, max_steps, expected_statuses
):
    result = run_agent(customer_request)

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= max_steps, (
        f"Too many tool calls for: {customer_request}. "
        f"Maximum allowed: {max_steps}, actual: {actual_steps}"
    )
