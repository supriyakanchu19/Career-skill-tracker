import sqlite3

# CONNECT DATABASE

conn = sqlite3.connect("career_tracker.db")

cursor = conn.cursor()

# DELETE OLD TABLE (OPTIONAL)

cursor.execute("DROP TABLE IF EXISTS users")

# CREATE NEW TABLE

cursor.execute("""

CREATE TABLE users (

    name TEXT PRIMARY KEY,

    career_goal TEXT,

    skills TEXT,

    certifications TEXT,

    projects TEXT,

    progress INTEGER

)

""")

conn.commit()

conn.close()

print("✅ Database Created Successfully!")