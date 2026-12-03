from flask import jsonify, request

# In-memory storage is for the educational lab only.
_accounts = {}
_next_id = 1


def reset_accounts():
    global _accounts, _next_id
    _accounts = {}
    _next_id = 1


def register_routes(app):
    @app.get("/")
    def health():
        return jsonify({"status": "ok", "service": "customer-accounts"}), 200

    @app.post("/accounts")
    def create_account():
        global _next_id
        payload = request.get_json(silent=True) or {}
        name, email = payload.get("name"), payload.get("email")
        if not name or not email:
            return jsonify({"error": "name and email are required"}), 400
        account = {"id": _next_id, "name": name, "email": email}
        _accounts[_next_id] = account
        _next_id += 1
        return jsonify(account), 201

    @app.get("/accounts")
    def list_accounts():
        return jsonify(list(_accounts.values())), 200

    @app.get("/accounts/<int:account_id>")
    def read_account(account_id):
        account = _accounts.get(account_id)
        if account is None:
            return jsonify({"error": "account not found"}), 404
        return jsonify(account), 200

    @app.put("/accounts/<int:account_id>")
    def update_account(account_id):
        account = _accounts.get(account_id)
        if account is None:
            return jsonify({"error": "account not found"}), 404
        payload = request.get_json(silent=True) or {}
        name, email = payload.get("name"), payload.get("email")
        if not name or not email:
            return jsonify({"error": "name and email are required"}), 400
        account.update({"name": name, "email": email})
        return jsonify(account), 200

    @app.delete("/accounts/<int:account_id>")
    def delete_account(account_id):
        if account_id not in _accounts:
            return jsonify({"error": "account not found"}), 404
        del _accounts[account_id]
        return "", 204
