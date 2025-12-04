from app import mysql

# Mengambil semua transaksi dari database
def fetch_transactions():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, category, amount, description, date FROM transactions")
    results = cursor.fetchall()
    cursor.close()
    return results

# Menambahkan transaksi baru ke database
def add_transaction(data):
    cursor = mysql.connection.cursor()
    query = """
        INSERT INTO transactions (category, amount, description, date) 
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (data['category'], data['amount'], data['description'], data['date']))
    mysql.connection.commit()
    cursor.close()

# Memperbaharui transaksi berdasarkan ID
def update_transaction(transaction_id, data):
    cursor = mysql.connection.cursor()
    query = """
        UPDATE transactions 
        SET category=%s, amount=%s, description=%s, date=%s 
        WHERE id=%s
    """
    cursor.execute(query, (data['category'], data['amount'], data['description'], data['date'], transaction_id))
    mysql.connection.commit()
    cursor.close()

# Menghapus transaksi berdasarkan ID
def delete_transaction(transaction_id):
    cursor = mysql.connection.cursor()
    cursor.execute("DELETE FROM transactions WHERE id = %s", (transaction_id,))
    mysql.connection.commit()
    cursor.close()

# Menghitung jumlah total untuk kategori tertentu (A-E)
def calculate_category_total(category_id):
    cursor = mysql.connection.cursor()
    query = """
        SELECT SUM(amount) 
        FROM transactions
        WHERE category = %s
    """
    cursor.execute(query, (category_id,))
    result = cursor.fetchone()
    cursor.close()

    return float(result[0]) if result[0] is not None else 0

# Mengambil transaksi dengan filter kategori dan date range
def fetch_transactions_with_filters(categories, start_date, end_date):
    cursor = mysql.connection.cursor()

    # membangun base query
    query = "SELECT id, category, amount, description, date FROM transactions WHERE 1=1"
    params = []

    # Menambahkan filter kategori jika ada
    if categories:
        query += " AND category IN (" + ",".join(["%s"] * len(categories)) + ")"
        params.extend(categories)

    # Menambahkan filter date range jika ada
    if start_date:
        query += " AND date >= %s"
        params.append(start_date)
    if end_date:
        query += " AND date <= %s"
        params.append(end_date)

    # Menjalankan query dan mengambil hasilnya
    cursor.execute(query, params)
    results = cursor.fetchall()
    cursor.close()

    return results
