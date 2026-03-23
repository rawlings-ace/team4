import sqlite3

# 1. This creates the 'batteries' (the connection)
connection = sqlite3.connect("student_system.db")

# 2. This creates the 'remote control' (the cursor)
cursor = connection.cursor()

# --- NOW you can use cursor.execute below this line ---
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    grade TEXT
)
""")
# Update the table to include a 'photo' column
# We use 'IF NOT EXISTS' so it only builds it once
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    grade TEXT,
    photo_name TEXT
)
""")

# Ask for the photo filename
p_name = input("Enter the filename of the student's photo (e.g., enock.jpg): ")

# Save it along with the student info
cursor.execute("INSERT INTO students (name, grade, photo_name) VALUES (?, ?, ?)", 
               (new_name, new_grade, p_name))
import sqlite3

# 1. Open the filing cabinet
connection = sqlite3.connect("student_system.db")
cursor = connection.cursor()

# 2. Make sure the table exists (so the code doesn't crash)
cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, grade TEXT)")

# 3. ASK THE USER (That's you!) for info
new_name = input("Type the student's name: ")
new_grade = input("Type the student's grade (e.g., A, B, C): ")

# 4. PUT THE INFO INTO THE TABLE
# The '?' are like empty slots where the name and grade will go
cursor.execute("INSERT INTO students (name, grade) VALUES (?, ?)", (new_name, new_grade))

# 5. LOCK THE CABINET (Very important!)
connection.commit()
connection.close()

print(f"Success! {new_name} is now saved in the database.")
# --- ADDING ATTENDANCE LOGIC ---
# Open the connection again
connection = sqlite3.connect("student_system.db")
cursor = connection.cursor()

# Create the Attendance drawer
cursor.execute("CREATE TABLE IF NOT EXISTS attendance (name TEXT, date TEXT, status TEXT)")

# Ask for attendance info
att_name = input("Enter name for attendance: ")
att_status = input("Is the student Present or Absent?: ")
att_date = "2026-03-20" # You can change this to today's date

# Save it
cursor.execute("INSERT INTO attendance VALUES (?, ?, ?)", (att_name, att_date, att_status))

connection.commit()
connection.close()
print("Attendance recorded successfully in Notepad!")