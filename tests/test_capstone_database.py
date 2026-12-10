
import pytest


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: three orders reference nonexistent customers "
        "(order 1 -> 9003, order 24 -> 9002, order 48 -> 9001). "
        "Confirmed by running the integrity query against the original database."
    ),
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT o.id AS order_id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """

    violations = db.execute(query).fetchall()

    assert violations == [], (
        f"Found {len(violations)} orders without an existing customer: "
        f"{violations}"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: four customer records contain duplicate "
        "non-NULL emails in two groups: faraji.bello@example.com and "
        "neema.achola@example.com. Confirmed by running the integrity query "
        "against the original database."
    ),
)
def test_customer_emails_are_unique(db):
    query = """
        SELECT c.id AS customer_id, c.name, c.email
        FROM customers c
        JOIN (
            SELECT email
            FROM customers
            WHERE email IS NOT NULL
            GROUP BY email
            HAVING COUNT(*) > 1
        ) duplicates
        ON c.email = duplicates.email
        ORDER BY c.email, c.id;
    """

    violations = db.execute(query).fetchall()

    assert violations == [], (
        f"Found {len(violations)} customer records with duplicate emails: "
        f"{violations}"
    )

@pytest.mark.xfail(
    strict=True,
    reason=(
    "Known database defect: two orders (11 and 36) have no "
    "matching order_items records. Confirmed by running "
    "the integrity query against the original database."
)
)
def test_capstone_every_order_has_at_least_one_item(db):
    query = """
        SELECT
            o.id AS order_id,
            o.customer_id,
            o.status,
            o.total
        FROM orders o
        LEFT JOIN order_items oi
            ON o.id = oi.order_id
        WHERE oi.id IS NULL;
    """

    violations = db.execute(query).fetchall()

    assert violations == [], (
        f"Found {len(violations)} orders without items: "
        f"{violations}"
    )