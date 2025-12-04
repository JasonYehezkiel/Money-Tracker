from flask import Blueprint, request, jsonify
from app.models import fetch_transactions, add_transaction, update_transaction, delete_transaction, calculate_category_total, fetch_transactions_with_filters

bp = Blueprint('routes', __name__)

# Mengambil semua transaksi dari database dan mengembalikannya dalam format JSON
@bp.route('/api/transactions', methods=['GET'])
def get_transactions():
    transactions = fetch_transactions()
    result = [
        {"id": t[0], "category": t[1], "amount": float(t[2]), "description": t[3], "date": str(t[4])}
        for t in transactions
    ]
    return jsonify(result), 200

# Menambahkan transaksi baru ke database
@bp.route('/api/transactions', methods=['POST'])
def create_transaction():
    data = request.json
    add_transaction(data)
    return jsonify({"message": "Transaction added successfully"}), 201

# Memperbaharui transaksi berdasarkan ID yang diterima
@bp.route('/api/transactions/<int:transaction_id>', methods=['PUT'])
def update_transaction_route(transaction_id):
    data = request.json
    update_transaction(transaction_id, data)
    return jsonify({"message": "Transaction updated successfully"}), 200

# Menhapus transaksi berdasarkan ID yang diterima
@bp.route('/api/transactions/<int:transaction_id>', methods=['DELETE'])
def delete_transaction_route(transaction_id):
    delete_transaction(transaction_id)
    return jsonify({"message": "Transaction deleted successfully"}), 200

# Mengambil jumlah total untuk kategori tertentu
@bp.route('/api/transactions/category-total', methods=['GET'])
def get_category_total():
    category_id = request.args.get('categoryId')
    if not category_id:
        return jsonify({"error": "categoryId is required"}), 400

    total = calculate_category_total(category_id)
    
    return jsonify({"category": category_id, "total": str(total)}), 200

# Mengambil transaksi berdasarkan filter kategori dan date range
@bp.route('/api/transactions/filter', methods=['GET'])
def filter_transactions():
    # Dapatkan parameter kategori, dan pisahkan ke dalam list jika ada
    categories = request.args.get('categories')
    categories = categories.split(',') if categories else []

    start_date = request.args.get('startDate')
    end_date = request.args.get('endDate')

    # Memeriksa apakah ada filter yang diberikan
    if not categories and not start_date and not end_date:
        return jsonify({"error": "At least one filter parameter is required"}), 400

    transactions = fetch_transactions_with_filters(categories, start_date, end_date)
    result = [
        {"id": t[0], "category": t[1], "amount": float(t[2]), "description": t[3], "date": str(t[4])}
        for t in transactions
    ]
    return jsonify(result), 200

