from backend.app.database import Base, engine, SessionLocal
from backend.app.models import Department

def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing = db.query(Department).count()
        if existing == 0:
            for name, email in [("HR", "hr@company.com"), ("IT", "it@company.com"), ("Payroll","payroll@company.com")]:
                db.add(Department(name=name, email=email))
            db.commit()
            print("Seeded departments: HR, IT, Payroll")
        else:
            print("Departments already exist; skipping.")
    finally:
        db.close()

if __name__ == "__main__":
    run()
