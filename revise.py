import heapq
import sqlite3
from datetime import date, timedelta

db = sqlite3.connect("practice.db")
rows = db.execute("""SELECT name, day, confidence
                     FROM attempts JOIN problems ON problems.id = attempts.problem_id
                     ORDER BY attempts.id""")

latest = {}
for name, day, confidence in rows:
    latest[name] = (day, confidence)

gaps = {1: 1, 2: 2, 3: 4, 4: 7, 5: 14}
queue = []
for name, (day, confidence) in latest.items():
    due = date.fromisoformat(day) + timedelta(days=gaps.get(confidence, 1))
    if due <= date.today():
        heapq.heappush(queue, (due, confidence, name))

if not queue:
    print("Nothing to revise today.")
while queue:
    due, confidence, name = heapq.heappop(queue)
    print(name, "| due:", due, "| confidence:", confidence)

db.close()