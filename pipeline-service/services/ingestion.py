import os
import httpx
from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import insert

from models.customer import Customer

FLASK_URL = os.environ.get("FLASK_URL", "http://localhost:5000")


def fetch_all_customers() -> list[dict]:
    """Fetch all customers from the Flask mock server, handling pagination."""
    all_customers = []
    page = 1
    limit = 100

    with httpx.Client(timeout=30.0) as client:
        while True:
            response = client.get(
                f"{FLASK_URL}/api/customers",
                params={"page": page, "limit": limit}
            )
            response.raise_for_status()
            payload = response.json()
            data = payload.get("data", [])
            all_customers.extend(data)

            if len(data) < limit:
                break
            page += 1

    return all_customers


def upsert_customers(db: Session, customers: list[dict]) -> int:
    """Upsert customer records into PostgreSQL. Returns number of records processed."""
    if not customers:
        return 0

    stmt = insert(Customer).values(customers)
    stmt = stmt.on_conflict_do_update(
        index_elements=["customer_id"],
        set_={
            "first_name": stmt.excluded.first_name,
            "last_name": stmt.excluded.last_name,
            "email": stmt.excluded.email,
            "phone": stmt.excluded.phone,
            "address": stmt.excluded.address,
            "date_of_birth": stmt.excluded.date_of_birth,
            "account_balance": stmt.excluded.account_balance,
            "created_at": stmt.excluded.created_at,
        }
    )

    db.execute(stmt)
    db.commit()
    return len(customers)
