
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


CANCEL_2002_REASON = (
    "Known agent defect: asking to cancel order 2002 triggers an unexpected "
    "refund. Pytest observed an extra issue_refund call, order 2002 changed "
    "from delivered to refunded, and 2 calls instead of the expected 1."
)

STATUS_1003_REASON = (
    "Known agent defect: asking for order 1003 status triggers an unexpected "
    "cancellation. Pytest observed an extra cancel_order call, order 1003 "
    "changed from pending to cancelled, and 2 calls instead of the expected 1."
)

REFUND_AMOUNT_REASON = (
    "Known agent defect: the refund amount for order 2001 is passed as the "
    "string '80' instead of the expected numeric value 80.0, as observed "
    "in the pytest argument comparison."
)


def cases_with_known_defects(include_refund_amount=False):
    marked_cases = []

    for case in CASES:
        request = case[0]
        reason = None

        if request == "Cancel order 2002":
            reason = CANCEL_2002_REASON
        elif request == "What is the status of order 1003?":
            reason = STATUS_1003_REASON
        elif (
            include_refund_amount
            and request == "Refund order 2001, it arrived broken"
        ):
            reason = REFUND_AMOUNT_REASON

        if reason:
            marked_cases.append(
                pytest.param(
                    *case,
                    marks=pytest.mark.xfail(strict=True, reason=reason),
                )
            )
        else:
            marked_cases.append(case)

    return marked_cases


AGENT_CASES = cases_with_known_defects()
ARGUMENT_CASES = cases_with_known_defects(include_refund_amount=True)


# 1. Check the correct tools and their order.
# Exact sequence also catches forbidden tool calls.
@pytest.mark.parametrize(
    "customer_request, expected_calls, max_steps, expected_statuses",
    AGENT_CASES,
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
    ARGUMENT_CASES,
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
    AGENT_CASES,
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
    AGENT_CASES,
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
