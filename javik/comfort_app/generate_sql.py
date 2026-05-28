import sqlite3

conn = sqlite3.connect('instance/comfort.db')
cursor = conn.cursor()

lines = []
lines.append('BEGIN TRANSACTION;')
lines.append('')

for row in cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"):
    if row[0]:
        lines.append(row[0] + ';')
        lines.append('')

for row in cursor.execute("SELECT sql FROM sqlite_master WHERE type='index' AND sql IS NOT NULL"):
    lines.append(row[0] + ';')
    lines.append('')

cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")
tables = [r[0] for r in cursor.fetchall()]

for table in tables:
    cursor.execute(f'PRAGMA table_info({table})')
    columns = [c[1] for c in cursor.fetchall()]
    col_names = ', '.join(columns)
    placeholders = ', '.join(['?' for _ in columns])

    cursor.execute(f'SELECT * FROM {table}')
    rows = cursor.fetchall()
    for row in rows:
        values = []
        for v in row:
            if v is None:
                values.append('NULL')
            elif isinstance(v, str):
                values.append("'" + v.replace("'", "''") + "'")
            else:
                values.append(str(v))
        lines.append(f"INSERT INTO {table} ({col_names}) VALUES ({', '.join(values)});")
    if rows:
        lines.append('')

lines.append('COMMIT;')

with open('script.sql', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print(f'SQL script saved: {len(lines)} lines')
