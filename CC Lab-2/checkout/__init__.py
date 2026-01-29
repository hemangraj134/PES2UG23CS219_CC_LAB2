from database import get_db

def checkout_logic(user: str):
    db = get_db()

    # Get fees for events registered by this user
    rows = db.execute(
        """
        SELECT events.fee
        FROM events
        JOIN registrations ON events.id = registrations.event_id
        WHERE registrations.username = ?
        """,
        (user,)
    ).fetchall()

    # Direct sum — no CPU-bound loops
    total = sum(fee for (fee,) in rows)

    return total
