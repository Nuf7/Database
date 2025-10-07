import sqlite3

DB_Film = "Movies.db"

conn = sqlite3.connect(DB_Film)
cur = conn.cursor()

# Slet dubletter, behold én kopi
cur.execute("""
DELETE FROM movies
WHERE rowid NOT IN (
    SELECT MIN(rowid)
    FROM movies
    GROUP BY title, year
)
""")

conn.commit()
conn.close()

print("✅ Dubletter er fjernet, databasen har nu kun unikke film!")
