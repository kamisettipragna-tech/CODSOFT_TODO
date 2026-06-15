# app.py - Complete To-Do List Application
# CodSoft Internship - Task 1
# Folder: CODSOFT_TODO

from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)
TASKS_FILE = 'tasks.json'

def load_tasks():
    """Load tasks from JSON file"""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_tasks(tasks):
    """Save tasks to JSON file"""
    try:
        with open(TASKS_FILE, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, indent=4, ensure_ascii=False)
        return True
    except:
        return False

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks"""
    tasks = load_tasks()
    return jsonify(tasks)

@app.route('/api/tasks', methods=['POST'])
def add_task():
    """Add new task"""
    data = request.json
    tasks = load_tasks()
    
    new_task = {
        'id': len(tasks) + 1,
        'title': data.get('title', '').strip(),
        'description': data.get('description', '').strip(),
        'priority': data.get('priority', 'Medium'),
        'completed': False,
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'completed_at': None
    }
    
    if not new_task['title']:
        return jsonify({'error': 'Title is required'}), 400
    
    tasks.append(new_task)
    save_tasks(tasks)
    return jsonify(new_task), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update existing task"""
    data = request.json
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            if 'title' in data:
                task['title'] = data['title'].strip()
            if 'description' in data:
                task['description'] = data['description'].strip()
            if 'priority' in data:
                task['priority'] = data['priority']
            save_tasks(tasks)
            return jsonify(task)
    
    return jsonify({'error': 'Task not found'}), 404

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    tasks = load_tasks()
    tasks = [t for t in tasks if t['id'] != task_id]
    
    # Reorder IDs
    for i, task in enumerate(tasks, 1):
        task['id'] = i
    
    save_tasks(tasks)
    return jsonify({'message': 'Task deleted successfully'})

@app.route('/api/tasks/<int:task_id>/complete', methods=['PATCH'])
def complete_task(task_id):
    """Mark task as completed"""
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            task['completed_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_tasks(tasks)
            return jsonify(task)
    
    return jsonify({'error': 'Task not found'}), 404

@app.route('/api/tasks/<int:task_id>/undo', methods=['PATCH'])
def undo_task(task_id):
    """Mark task as incomplete"""
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = False
            task['completed_at'] = None
            save_tasks(tasks)
            return jsonify(task)
    
    return jsonify({'error': 'Task not found'}), 404

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get task statistics"""
    tasks = load_tasks()
    total = len(tasks)
    completed = sum(1 for t in tasks if t['completed'])
    pending = total - completed
    
    priority_stats = {
        'High': {'total': 0, 'completed': 0},
        'Medium': {'total': 0, 'completed': 0},
        'Low': {'total': 0, 'completed': 0}
    }
    
    for task in tasks:
        priority_stats[task['priority']]['total'] += 1
        if task['completed']:
            priority_stats[task['priority']]['completed'] += 1
    
    return jsonify({
        'total': total,
        'completed': completed,
        'pending': pending,
        'completion_rate': round((completed/total*100) if total > 0 else 0, 1),
        'priority_stats': priority_stats
    })

@app.route('/api/clear-completed', methods=['DELETE'])
def clear_completed():
    """Delete all completed tasks"""
    tasks = load_tasks()
    tasks = [t for t in tasks if not t['completed']]
    
    # Reorder IDs
    for i, task in enumerate(tasks, 1):
        task['id'] = i
    
    save_tasks(tasks)
    return jsonify({'message': 'All completed tasks cleared'})

if __name__ == '__main__':
    print("="*60)
    print("📝 TO-DO LIST APPLICATION - CODSOFT INTERNSHIP")
    print("="*60)
    print(f"📁 Folder: CODSOFT_TODO")
    print(f"📍 Location: C:\\Users\\kamis\\Desktop\\CODSOFT_TODO")
    print("\n✅ Server started successfully!")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("📝 Press CTRL+C to stop the server")
    print("="*60)
    app.run(debug=True, port=5000)