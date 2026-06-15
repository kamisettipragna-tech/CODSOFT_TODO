# CODSOFT_TODO
# 📝 To-Do List Application - CodSoft Internship Task 1

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.3-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Project Overview

A **professional, full-stack web-based task management system** built with Flask (Python backend) and modern HTML/CSS/JavaScript frontend. Created as **Task 1** for the **CodSoft Internship Program**.

This application helps users manage their daily tasks efficiently with an intuitive interface and real-time statistics tracking.

---

## ✨ Features

### Core Functionality
| Feature | Description |
|---------|-------------|
| ✅ **Create Tasks** | Add tasks with title, description, and priority level |
| 👁️ **View Tasks** | See all tasks organized in pending/completed sections |
| ✏️ **Update Tasks** | Edit task details anytime |
| 🗑️ **Delete Tasks** | Remove individual tasks or clear all completed tasks |

### Advanced Features
| Feature | Description |
|---------|-------------|
| 🎯 **Priority Levels** | High (🔴), Medium (🟡), Low (🟢) priorities |
| 📊 **Live Statistics** | Real-time dashboard showing total, completed, pending, and completion rate |
| 💾 **Persistent Storage** | Tasks automatically saved to JSON file |
| 🔄 **Undo/Redo** | Revert completed tasks back to pending |
| 📱 **Responsive Design** | Works perfectly on desktop, tablet, and mobile |
| 🎨 **Modern UI** | Gradient design with smooth animations |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python Flask** | Backend server & REST API |
| **HTML5** | Website structure |
| **CSS3** | Styling, animations, responsive design |
| **JavaScript** | Frontend interactivity & API calls |
| **JSON** | Data storage |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.6 or higher
- pip (Python package manager)
- Git (optional)

### Step-by-Step Installation

#### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/CODSOFT_TODO.git
cd CODSOFT_TODO
CODSOFT_TODO/
│
├── app.py              # Flask backend with REST API
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
├── tasks.json         # Persistent task storage (auto-created)
│
├── templates/         # HTML templates folder
│   └── index.html    # Main webpage
│
└── static/           # Static assets folder
    ├── style.css     # CSS styling
    └── script.js     # JavaScript functionality

---

## 📝 **How to Add README.md to GitHub**

### **Method 1: Directly on GitHub Website**

1. **Go to your repository:** `https://github.com/YOUR_USERNAME/CODSOFT_TODO`

2. **Click "Add file"** → **"Create new file"**

3. **Name the file:** `README.md`

4. **Copy the entire code above** and paste it

5. **Scroll down** → Click **"Commit new file"**

### **Method 2: Using VS Code**

1. **In VS Code**, create new file → `README.md`

2. **Copy and paste** the entire code above

3. **Save file** (Ctrl + S)

4. **Upload to GitHub:**
```bash
git add README.md
git commit -m "Add professional README documentation"
git push
CODSOFT_TODO/
├── app.py
├── requirements.txt
├── README.md          ← NEW!
├── index.html
├── style.css
├── script.js
├── todo_app.py
└── my_tasks.json
