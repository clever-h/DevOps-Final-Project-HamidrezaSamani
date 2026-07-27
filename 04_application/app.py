from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "alive"})

@app.route('/api/tasks', methods=['GET', 'POST'])
def tasks():
    if request.method == 'GET':
        return jsonify([
            {"id": 1, "title": "Task 1", "completed": False},
            {"id": 2, "title": "Task 2", "completed": True}
        ])
    return jsonify({"message": "Task created", "id": 3})

@app.route('/api/tasks/<int:task_id>', methods=['GET', 'PUT', 'DELETE'])
def task_detail(task_id):
    if request.method == 'GET':
        return jsonify({"id": task_id, "title": f"Task {task_id}", "completed": False})
    return jsonify({"message": f"Task {task_id} updated"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
