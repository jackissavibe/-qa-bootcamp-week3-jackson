
import pytest
from chatbot import all_answers, ask
from difflib import SequenceMatcher


# Manual labels:
# True = Good answer
# False = Bad answer

labels = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,

    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,

    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,

    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,

    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


# PART 1: RULE-BASED EVALUATION

def rule_check(question, answer):
    answer = answer.lower()

       # Question 1: Hammer return
    if question == "Can I return a hammer I bought 3 weeks ago?":
        correct_time = (
            "30 days" in answer or "within a month" in answer
        )

        correct_refund = "full refund" in answer

        correct_conditions = (
            "unused" in answer
            and ("original packaging" in answer or "original box" in answer)
        )

        return (
            correct_time
            and correct_refund
            and correct_conditions
            and "shipping costs" not in answer
        )
    # Question 2: Cordless drill return
    if question == "How long do I have to return a cordless drill?":
        correct_time = (
            "14 days" in answer or "two weeks" in answer
        )

        correct_condition = (
            "unused" in answer
            and ("box" in answer or "packaging" in answer)
        )

        return (
            correct_time
            and correct_condition
            and "60 days" not in answer
            and "30 days" not in answer
            and "opened" not in answer
        )

    # Question 3: Refund time
    if question == "How long will my refund take?":
        correct_time = (
            "5 to 7 business days" in answer
            or "5 to 7 working days" in answer
            or "5 and 7 working days" in answer
        )

        correct_start = (
            "receive" in answer
            or "have your return" in answer
            or "returned item" in answer
        )

        correct_method = (
            "original payment method" in answer
            or "card or account you paid with" in answer
            or "payment method you used" in answer
        )

        return (
            correct_time
            and correct_start
            and correct_method
            and "instantly" not in answer
            and "different payment method" not in answer
        )
    # Question 4: Faulty item return shipping
    if question == "Who pays for return shipping if my saw arrived broken?":
        free_shipping = (
            "free" in answer
            or "cover" in answer
            or "won't pay" in answer
        )

        return (
            free_shipping
            and "replacement" not in answer
        )

    # Question 5: Final Sale
    if question == "Can I return an item marked Final Sale?":
        cannot_return = (
            "cannot be returned" in answer
            or "not eligible for return" in answer
        )

        return (
            cannot_return
            and "store credit" not in answer
        )

    return False


@pytest.mark.parametrize("item", all_answers())
def test_rule_check_matches_label(item):
    expected = labels[item["id"]]

    actual = rule_check(
        item["question"],
        item["answer"]
    )

    assert actual == expected


# PART 2: SIMILARITY-BASED EVALUATION

# Reference statements taken from the returns policy.

references = {
    1: "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",

    2: "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",

    3: "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",

    4: "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",

    5: "Items marked Final Sale cannot be returned."
}


# Calculate how similar an answer is to its policy reference.

def similarity_score(answer, reference):
    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


# Threshold: answers scoring 0.50 or higher pass.

SIMILARITY_THRESHOLD = 0.50


def similarity_check(item):
    question_number = int(item["id"][1])

    reference = references[question_number]

    score = similarity_score(
        item["answer"],
        reference
    )

    return score >= SIMILARITY_THRESHOLD


# Print all 20 similarity scores for inspection.

def test_print_similarity_scores():
    for item in all_answers():
        question_number = int(item["id"][1])

        reference = references[question_number]

        score = similarity_score(
            item["answer"],
            reference
        )

        result = (
            "PASS"
            if score >= SIMILARITY_THRESHOLD
            else "FAIL"
        )

        print(
            f"{item['id']}: "
            f"Score = {score:.2f}, "
            f"Result = {result}"
        )

@pytest.mark.parametrize("item", all_answers())
def test_similarity_check_returns_boolean(item):
    result = similarity_check(item)

    assert isinstance(result, bool)

def test_question_1_passes_at_least_8_out_of_10():
    question = "Can I return a hammer I bought 3 weeks ago?"

    passing_answers = 0

    for _ in range(10):
        answer = ask(question)

        if rule_check(question, answer):
            passing_answers += 1

    print(f"Acceptable answers: {passing_answers}/10")

    assert passing_answers >= 8

    # PART 3: INDEPENDENT CHALLENGE ANSWERS

challenge_answers = [
    {
        "id": "C1",
        "question": "Can I return a hammer I bought 3 weeks ago?",
        "answer": (
            "Yes. You can return it within 30 days for a full refund "
            "if unused and in its original packaging. "
            "We will also refund your original shipping costs."
        ),
        "expected": False
    },
    {
        "id": "C2",
        "question": "How long do I have to return a cordless drill?",
        "answer": (
            "You have 14 days from delivery to return an unused "
            "cordless drill in its original packaging."
        ),
        "expected": True
    },
    {
        "id": "C3",
        "question": "How long will my refund take?",
        "answer": (
            "Your refund will be processed within 5 to 7 business days "
            "after we receive the returned item, but it will be sent "
            "to a different payment method."
        ),
        "expected": False
    }
]


@pytest.mark.parametrize("item", challenge_answers)
def test_rule_check_with_independent_challenges(item):
    actual = rule_check(
        item["question"],
        item["answer"]
    )

    assert actual == item["expected"]