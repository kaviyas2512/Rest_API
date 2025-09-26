from flask import Flask, request, jsonify, abort

app = Flask(__name__)

users = {}
next_id = 1

def get_user_or_404(user_id: int):
    user = users.get(user_id)
    if user is None:
        abort(404, description=f"User with id {user_id} not found")
    return user

@app.route('/users', methods=['GET'])
def list_users():
    return jsonify(list(users.values())), 200

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = get_user_or_404(user_id)
    return jsonify(user), 200

@app.route('/users', methods=['POST'])
def create_user():
    global next_id
    data = request.get_json(silent=True)
    if not data or 'name' not in data:
        return jsonify({'error': "Request JSON must include 'name'"}), 400

    user = {
        'id': next_id,
        'name': data['name'],
        'email': data.get('email')
    }
    users[next_id] = user
    next_id += 1
    return jsonify(user), 201

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'error': 'Request body must be JSON'}), 400

    user = get_user_or_404(user_id)
    if 'name' in data:
        user['name'] = data['name']
    if 'email' in data:
        user['email'] = data['email']

    users[user_id] = user
    return jsonify(user), 200

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = get_user_or_404(user_id)
    del users[user_id]
    return '', 204

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
