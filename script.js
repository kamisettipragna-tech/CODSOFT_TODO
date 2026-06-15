// script.js - Frontend Logic for To-Do List
// CodSoft Internship - Task 1 | Folder: CODSOFT_TODO

let currentEditTaskId = null;

document.addEventListener('DOMContentLoaded', () => {
    loadTasks();
    loadStats();
    
    document.getElementById('addTaskForm').addEventListener('submit', addTask);
    document.getElementById('editTaskForm').addEventListener('submit', saveEdit);
    document.getElementById('clearCompletedBtn').addEventListener('click', clearCompleted);
    
    document.querySelector('.close').addEventListener('click', closeModal);
    window.addEventListener('click', (e) => {
        if (e.target === document.getElementById('editModal')) {
            closeModal();
        }
    });
});

async function loadTasks() {
    try {
        const response = await fetch('/api/tasks');
        const tasks = await response.json();
        
        const pendingTasks = tasks.filter(t => !t.completed);
        const completedTasks = tasks.filter(t => t.completed);
        
        displayTasks(pendingTasks, 'pendingTasksList', false);
        displayTasks(completedTasks, 'completedTasksList', true);
        
        document.getElementById('pendingCount').textContent = pendingTasks.length;
        document.getElementById('completedCount').textContent = completedTasks.length;
    } catch (error) {
        console.error('Error:', error);
    }
}

function displayTasks(tasks, containerId, isCompleted) {
    const container = document.getElementById(containerId);
    
    if (tasks.length === 0) {
        container.innerHTML = '<div class="empty-state">✨ No tasks here!</div>';
        return;
    }
    
    container.innerHTML = tasks.map(task => `
        <div class="task-card ${isCompleted ? 'completed' : ''}">
            <div class="task-title">${escapeHtml(task.title)}</div>
            ${task.description ? `<div class="task-description">${escapeHtml(task.description)}</div>` : ''}
            <div>
                <span class="task-priority priority-${task.priority}">
                    ${task.priority === 'High' ? '🔴' : task.priority === 'Medium' ? '🟡' : '🟢'} ${task.priority}
                </span>
            </div>
            <div class="task-date">📅 ${task.created_at || 'Just now'}</div>
            <div class="task-actions">
                ${!isCompleted ? `
                    <button class="complete-btn" onclick="markComplete(${task.id})">✅ Complete</button>
                    <button class="edit-btn" onclick="openEditModal(${task.id})">✏️ Edit</button>
                ` : `
                    <button class="undo-btn" onclick="undoComplete(${task.id})">↩️ Undo</button>
                `}
                <button class="delete-btn" onclick="deleteTask(${task.id})">🗑️ Delete</button>
            </div>
        </div>
    `).join('');
}

async function addTask(e) {
    e.preventDefault();
    
    const title = document.getElementById('taskTitle').value;
    const description = document.getElementById('taskDesc').value;
    const priority = document.getElementById('taskPriority').value;
    
    if (!title.trim()) {
        showToast('Please enter a task title', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/tasks', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title, description, priority })
        });
        
        if (response.ok) {
            document.getElementById('addTaskForm').reset();
            await loadTasks();
            await loadStats();
            showToast('Task added successfully! 🎉', 'success');
        }
    } catch (error) {
        showToast('Error adding task', 'error');
    }
}

async function markComplete(taskId) {
    try {
        const response = await fetch(`/api/tasks/${taskId}/complete`, { method: 'PATCH' });
        if (response.ok) {
            await loadTasks();
            await loadStats();
            showToast('Task completed! Great job! 🎉', 'success');
        }
    } catch (error) {
        showToast('Error completing task', 'error');
    }
}

async function undoComplete(taskId) {
    try {
        const response = await fetch(`/api/tasks/${taskId}/undo`, { method: 'PATCH' });
        if (response.ok) {
            await loadTasks();
            await loadStats();
            showToast('Task moved back to pending', 'info');
        }
    } catch (error) {
        showToast('Error', 'error');
    }
}

async function deleteTask(taskId) {
    if (confirm('Delete this task?')) {
        try {
            const response = await fetch(`/api/tasks/${taskId}`, { method: 'DELETE' });
            if (response.ok) {
                await loadTasks();
                await loadStats();
                showToast('Task deleted', 'success');
            }
        } catch (error) {
            showToast('Error deleting task', 'error');
        }
    }
}

async function clearCompleted() {
    if (confirm('Delete all completed tasks?')) {
        try {
            const response = await fetch('/api/clear-completed', { method: 'DELETE' });
            if (response.ok) {
                await loadTasks();
                await loadStats();
                showToast('Completed tasks cleared', 'success');
            }
        } catch (error) {
            showToast('Error', 'error');
        }
    }
}

async function openEditModal(taskId) {
    currentEditTaskId = taskId;
    
    try {
        const response = await fetch('/api/tasks');
        const tasks = await response.json();
        const task = tasks.find(t => t.id === taskId);
        
        if (task) {
            document.getElementById('editTitle').value = task.title;
            document.getElementById('editDesc').value = task.description || '';
            document.getElementById('editPriority').value = task.priority;
            document.getElementById('editModal').style.display = 'block';
        }
    } catch (error) {
        showToast('Error loading task', 'error');
    }
}

async function saveEdit(e) {
    e.preventDefault();
    
    const updatedTask = {
        title: document.getElementById('editTitle').value,
        description: document.getElementById('editDesc').value,
        priority: document.getElementById('editPriority').value
    };
    
    try {
        const response = await fetch(`/api/tasks/${currentEditTaskId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(updatedTask)
        });
        
        if (response.ok) {
            closeModal();
            await loadTasks();
            await loadStats();
            showToast('Task updated!', 'success');
        }
    } catch (error) {
        showToast('Error updating task', 'error');
    }
}

async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        const stats = await response.json();
        
        document.getElementById('totalTasks').textContent = stats.total;
        document.getElementById('completedTasks').textContent = stats.completed;
        document.getElementById('pendingTasks').textContent = stats.pending;
        document.getElementById('completionRate').textContent = `${stats.completion_rate}%`;
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

function showToast(message, type) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type}`;
    toast.style.display = 'block';
    setTimeout(() => { toast.style.display = 'none'; }, 3000);
}

function closeModal() {
    document.getElementById('editModal').style.display = 'none';
    currentEditTaskId = null;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}