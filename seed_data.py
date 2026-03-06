from database import initialize_database, get_connection

initialize_database()

conn = get_connection()
cursor = conn.cursor()

# Insert Environment
cursor.execute("""
INSERT INTO environments (name, description)
VALUES ('High Temperature Lab', 'Extreme heat exposure')
""")

environment_id = cursor.lastrowid

# Insert Factors
cursor.execute("""
INSERT INTO factors 
(name, description, environment_id, damage_health, damage_energy, effect_temperature)
VALUES ('Heat Shock', 'Sudden temperature spike', ?, 30, 20, 5)
""", (environment_id,))

conn.commit()
conn.close()

print("Test data inserted successfully!")