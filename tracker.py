import sqlite3
from datetime import date, timedelta

db = sqlite3.connect("practice.db")
db.execute("""CREATE TABLE IF NOT EXISTS problems (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE COLLATE NOCASE,
    topic TEXT,
    difficulty TEXT)""")
db.execute("""CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY,
    problem_id INTEGER REFERENCES problems(id),
    day TEXT,
    result TEXT,
    minutes INTEGER,
    confidence INTEGER)""")

name = input("Problem name: ").strip()
found = db.execute("SELECT id FROM problems WHERE name = ?", (name,)).fetchone()

if found is None:
    topic = input("Topic: ").strip()
    difficulty = ""
    while difficulty not in ("easy", "medium", "hard"):
        difficulty = input("Difficulty (Easy/Medium/Hard): ").strip().lower()
    new = db.execute("INSERT INTO problems (name, topic, difficulty) VALUES (?, ?, ?)",
                     (name, topic, difficulty))
    problem_id = new.lastrowid
else:
    print("You have tried this problem before.")
    problem_id = found[0]

result = ""
while result not in ("solved", "hint", "not solved"):
    result = input("Result (solved/hint/not solved): ").strip().lower()

minutes = ""
while not minutes.isdecimal():
    minutes = input("Minutes taken: ").strip()

confidence = ""
while confidence not in ("1", "2", "3", "4", "5"):
    confidence = input("Confidence (1 to 5): ").strip()

db.execute("INSERT INTO attempts (problem_id, day, result, minutes, confidence) VALUES (?, ?, ?, ?, ?)",
           (problem_id, str(date.today()), result, minutes, confidence))
db.commit()
gaps = {"1": 1, "2": 2, "3": 4, "4": 7, "5": 14}
days = gaps.get(confidence, 1)
print("Revise this again on:", date.today() + timedelta(days=days))

print("All attempts:")
for row in db.execute("""SELECT name, topic, day, result, minutes, confidence
                         FROM attempts JOIN problems ON problems.id = attempts.problem_id"""):
    print(row)

db.close()