import mysql.connector
from datetime import datetime, timedelta

class LibrarySystem:
    def __init__(self):
        self.student_id = input("Enter Student ID: ")
        self.name = input("Enter Name: ")
        self.book_title = input("Enter Book Title: ")
        self.borrow_date = datetime.now().date()
        self.return_days = int(input("Borrow for how many days? "))
        self.due_date = self.borrow_date + timedelta(days=self.return_days)
        self.returned = False
        self.fine_per_day = 10  # ₹10 per late day

    def return_book(self):
        return_date_str = input("Enter actual return date (YYYY-MM-DD): ")
        return_date = datetime.strptime(return_date_str, "%Y-%m-%d").date()
        self.returned = True
        if return_date > self.due_date:
            late_days = (return_date - self.due_date).days
            fine = late_days * self.fine_per_day
            print(f"Late by {late_days} days. Fine: ₹{fine}")
        else:
            print("Returned on time. No fine.")
        self.save_to_database(return_date)

    def save_to_database(self, return_date):
        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="your_password",
                database="library_db"
            )
            cursor = db.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS borrowed_books (
                    student_id VARCHAR(20),
                    name VARCHAR(100),
                    book_title VARCHAR(100),
                    borrow_date DATE,
                    due_date DATE,
                    return_date DATE,
                    fine INT
                )
            """)
            fine = 0
            if return_date > self.due_date:
                fine = (return_date - self.due_date).days * self.fine_per_day

            sql = """
            INSERT INTO borrowed_books
            (student_id, name, book_title, borrow_date, due_date, return_date, fine)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            values = (self.student_id, self.name, self.book_title,
                      self.borrow_date, self.due_date, return_date, fine)
            cursor.execute(sql, values)
            db.commit()
            print("✅ Book return data saved to database.")
        except mysql.connector.Error as err:
            print("❌ Database error:", err)
        finally:
            if db.is_connected():
                cursor.close()
                db.close()

# Run the program
lib = LibrarySystem()
lib.return_book()
