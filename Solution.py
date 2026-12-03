
import sqlite3
import csv

# 1. Database banana - Colab me hi ban jayegi
con = sqlite3.connect('week01_ledger.sqlite')
con.execute('DROP TABLE IF EXISTS events')
con.execute('CREATE TABLE events (seq INTEGER PRIMARY KEY, event TEXT NOT NULL, approved_by TEXT NOT NULL)')

# 2. 4 Records dalna - Yehi tera Extension wala kaam hai (C-003 wala)
records = [
    ('Issue certificate C-001', 'Registrar'),
    ('Issue certificate C-002', 'Registrar'),
    ('Revoke certificate C-001', 'Registrar'),
    ('Issue certificate C-003', 'Registrar')
]
con.executemany('INSERT INTO events(event, approved_by) VALUES(?, ?)', records)
con.commit()

# 3. Records nikalna
rows = con.execute('SELECT seq, event, approved_by FROM events ORDER BY seq').fetchall()

# 4. CSV file banana
with open('week01_ledger.csv', 'w', newline='', encoding='utf-8') as output:
    w = csv.writer(output)
    w.writerow(['seq', 'event', 'approved_by'])
    w.writerows(rows)

print('CENTRAL DATABASE (SQLite):')
for r in rows:
    print(' ', r)

# 5. Ab Conflict wala khel - 2 copies banana
registrar_copy = list(rows)
employer_copy = list(rows)

# Employer ne cheating ki, C-002 ko C-999 kar diya
employer_copy[1] = (employer_copy[1][0], 'Issue certificate C-999', employer_copy[1][2])

print('\nSHARED-COPY EXPERIMENT:')
for a, b in zip(registrar_copy, employer_copy):
    if a != b:
        print('CONFLICT DETECTED:', a, 'versus', b)

print('Audit question: WHO is authorized to decide the correct record?')
print('PASS: central ledger stored; independently modified copies disagree.')
con.close()
