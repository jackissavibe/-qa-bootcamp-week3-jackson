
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
