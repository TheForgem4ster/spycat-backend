import random
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from . import models

# --- Database setup ---
SQLALCHEMY_DATABASE_URL = "sqlite:///./spycat.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def seed_db():
    """
    Seed the database with initial data for Cats, Missions, and Targets.
    This function is idempotent: it does nothing if Cats already exist.
    """
    db: Session = SessionLocal()
    try:
        if db.query(models.Cat).first():
            return

        # --- Create Cats ---
        cats_data = [
            {"name": "Whiskers", "years_experience": 3, "breed": "Siamese", "salary": 500},
            {"name": "Shadow", "years_experience": 5, "breed": "Maine Coon", "salary": 700},
            {"name": "Luna", "years_experience": 2, "breed": "Bengal", "salary": 450},
            {"name": "Milo", "years_experience": 4, "breed": "Persian", "salary": 600},
            {"name": "Oliver", "years_experience": 6, "breed": "Sphynx", "salary": 800},
        ]

        cat_objs = []
        for cat in cats_data:
            c = models.Cat(**cat)
            db.add(c)
            cat_objs.append(c)
        db.commit()

        # --- Create Missions & Targets ---
        mission_names = [
            "Steal Secrets",
            "Observe Target",
            "Report Activities",
            "Recon Operation",
            "Secure Data",
            "Undercover Task",
            "Investigate HQ",
            "Surveillance",
        ]
        num_missions = random.randint(5, 8)
        selected_names = random.sample(mission_names, num_missions)

        for name in selected_names:
            # Random cat for the mission (or None)
            cat = random.choice(cat_objs + [None])
            mission = models.Mission(cat=cat, completed=False)

            # 1-3 random targets
            num_targets = random.randint(1, 3)
            for i in range(1, num_targets + 1):
                target_name = f"{name} - Target {i}"
                country = random.choice(
                    ["USA", "UK", "France", "Germany", "Spain", "Japan", "China", "Canada"]
                )
                notes = random.choice(["", "Initial observation", "Waiting for intel", "Patrol completed"])
                target = models.Target(
                    name=target_name,
                    country=country,
                    notes=notes,
                    completed=False
                )
                mission.targets.append(target)

            db.add(mission)

        db.commit()
        print("Database seeded successfully!")

    finally:
        db.close()