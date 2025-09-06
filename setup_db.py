import sqlite3
import pandas as pd
import os

# Connect to SQLite database (it will create the file if it doesn't exist)
conn = sqlite3.connect('inflation_data.db')
cursor = conn.cursor()

# Load CSV files
item_df = pd.read_csv('itemIndex.csv')
state_df = pd.read_csv('stateIndex.csv')

# Create tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS item_index (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT,
    year INTEGER,
    month INTEGER,
    combined_index REAL,
    date TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS state_index (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    month INTEGER,
    combined REAL,
    rural REAL,
    urban REAL,
    date TEXT
)
''')

# Insert data into tables
item_df['date'] = pd.to_datetime(item_df['year'].astype(str) + '-' + item_df['month'].astype(str) + '-01').dt.strftime('%Y-%m-%d')
state_df['date'] = pd.to_datetime(state_df['year'].astype(str) + '-' + state_df['month'].astype(str) + '-01').dt.strftime('%Y-%m-%d')

item_df.to_sql('item_index', conn, if_exists='replace', index=False)
state_df.to_sql('state_index', conn, if_exists='replace', index=False)

# Create indexes for better performance
cursor.execute('CREATE INDEX IF NOT EXISTS idx_item_date ON item_index (date)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_item_description ON item_index (description)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_state_date ON state_index (date)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_state_state ON state_index (state)')

conn.commit()
conn.close()

print("Database setup complete!")
