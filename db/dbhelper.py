from sqlite3 import connect, Row

database: str = 'db/school.db'

def getprocess(sql: str, vals: list) -> list:
    conn = connect(database)
    conn.row_factory = Row
    cursor = conn.cursor()
    cursor.execute(sql, vals)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def postprocess(sql: str, vals: list) -> bool:
    try:
        conn = connect(database)
        cursor = conn.cursor()
        cursor.execute(sql, vals)
        conn.commit()
        result = cursor.rowcount > 0
    except Exception as e:
        print(f"Error: {e}")
        result = False
    finally:
        cursor.close()
        conn.close()
    return result

def getall(table: str) -> list:
    sql = f"SELECT * FROM {table}"
    return getprocess(sql, [])

def getrecord(table: str, **kwargs) -> list:
    keys = list(kwargs.keys())
    vals = list(kwargs.values())
    fields = " AND ".join([f"{k}=?" for k in keys])
    sql = f"SELECT * FROM {table} WHERE {fields}"
    return getprocess(sql, vals)

def addrecord(table: str, **kwargs) -> bool:
    keys = list(kwargs.keys())
    vals = list(kwargs.values())
    placeholders = ",".join(["?"] * len(keys))
    sql = f"INSERT INTO {table}({','.join(keys)}) VALUES ({placeholders})"
    return postprocess(sql, vals)

def deleterecord(table: str, **kwargs) -> bool:
    keys = list(kwargs.keys())
    vals = list(kwargs.values())
    fields = " AND ".join([f"{k}=?" for k in keys])
    sql = f"DELETE FROM {table} WHERE {fields}"
    return postprocess(sql, vals)

def updaterecord(table: str, **kwargs) -> bool:
    try:
        id_field = 'idno'
        if id_field not in kwargs:
            print("Error: Missing 'idno' field for update.")
            return False

        id_value = kwargs[id_field]
        updates = ", ".join([f"{k}=?" for k in kwargs.keys() if k != id_field])
        vals = [kwargs[k] for k in kwargs.keys() if k != id_field]

        sql = f"UPDATE {table} SET {updates} WHERE {id_field}=?"
        vals.append(id_value)

        print("DEBUG SQL:", sql)
        print("DEBUG VALUES:", vals)

        return postprocess(sql, vals)
    except Exception as e:
        print(f"Error in updaterecord: {e}")
        return False
