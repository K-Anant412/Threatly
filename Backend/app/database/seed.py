
from sqlalchemy import select

from app.database.connection import SessionLocal
from app.models import Role


DEFAULT_ROLES = [
    {
        "name": "user",
        "description": "Regular Threatly platform user"
    },
    {
        "name": "analyst",
        "description": "Cybersecurity threat investigator"
    },
    {
        "name": "admin",
        "description": "Threatly platform administrator"
    }
]


def seed_roles():
    with SessionLocal() as db:
        try:
            for role_data in DEFAULT_ROLES:

                existing_role = db.scalar(
                    select(Role).where(
                        Role.name == role_data["name"]
                    )
                )

                if existing_role is None:
                    db.add(Role(**role_data))

            db.commit()
            print("Default roles seeded successfully.")

        except Exception:
            db.rollback()
            raise


if __name__ == "__main__":
    seed_roles()
