import sqlite3


db = sqlite3.connect("teamforge.db")
cursor = db.cursor()

cursor.execute(
    "INSERT OR IGNORE INTO roles(name) VALUES (?)",
    ("Admin",),
)

admin_role = cursor.execute(
    "SELECT id FROM roles WHERE name = ?",
    ("Admin",),
).fetchone()

user = cursor.execute(
    "SELECT id, name, email FROM users WHERE email = ?",
    ("rabia4@test.com",),
).fetchone()

if user is None:
    print("Kullanıcı bulunamadı.")
else:
    cursor.execute(
        """
        INSERT INTO user_roles(user_id, role_id, level)
        SELECT ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1
            FROM user_roles
            WHERE user_id = ? AND role_id = ?
        )
        """,
        (
            user[0],
            admin_role[0],
            5,
            user[0],
            admin_role[0],
        ),
    )

    db.commit()

    print("Admin rolü bağlandı.")
    print("Kullanıcı:", user)
    print("Admin role id:", admin_role[0])

db.close()