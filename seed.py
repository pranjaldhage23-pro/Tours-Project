import os
import sqlite3
from app import app, db, User, Booking
from werkzeug.security import generate_password_hash

def seed_database():
    """Drops any existing database tables, recreates them, and populates initial demo data."""
    print("Initializing Database...")
    
    with app.app_context():
        # Drop all tables cleanly
        db.drop_all()
        # Create all tables mappings to Models
        db.create_all()

        print("1. Tables structure created successfully in travel.db.")

        # Seed initial admin user
        admin_email = "admin@travel.com"
        admin_pass = generate_password_hash("password123", method="pbkdf2:sha256")
        
        user_1 = User(email=admin_email, password=admin_pass)
        db.session.add(user_1)
        db.session.commit()

        print(f"2. Seeded initial User: {admin_email} / password123.")

        # Seed initial booking data
        booking_1 = Booking(
            destination="Hawaii",
            guests=2,
            arrival_date="2026-05-15",
            leaving_date="2026-05-22",
            user_id=user_1.id
        )
        
        booking_2 = Booking(
            destination="Paris",
            guests=1,
            arrival_date="2026-06-01",
            leaving_date="2026-06-14",
            user_id=user_1.id
        )

        db.session.add(booking_1)
        db.session.add(booking_2)
        db.session.commit()

        print("3. Seeded initial valid bookings attached to Admin user.")
        
        print("\nAll database seeding completed!")

if __name__ == '__main__':
    seed_database()
