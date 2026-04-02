import os
import sqlite3

# Create database
db_path = 'db.sqlite3'
if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)
c = conn.cursor()

# Create Movie table
c.execute('''
CREATE TABLE myapp_movie (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    year INTEGER NOT NULL,
    description TEXT,
    image_url VARCHAR(200),
    rating DECIMAL(3,1) DEFAULT 0.0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

# Create Django migrations table
c.execute('''
CREATE TABLE django_migrations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    applied DATETIME NOT NULL
)
''')

c.execute("INSERT INTO django_migrations (app, name, applied) VALUES ('myapp', '0001_initial', datetime('now'))")

# Create Django sessions table (needed for CSRF)
c.execute('''
CREATE TABLE django_session (
    session_key VARCHAR(40) PRIMARY KEY,
    session_data TEXT,
    expire_date DATETIME NOT NULL
)
''')

conn.commit()
conn.close()
print('Database created successfully!')
