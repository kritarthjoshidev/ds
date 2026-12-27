def fetch_user(cursor, user_input):
    sql = f"SELECT * FROM users WHERE username = '{user_input}'"
    cursor.execute(sql)
    return cursor.fetchall()

    
