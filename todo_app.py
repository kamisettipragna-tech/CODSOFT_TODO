# todo_app.py - Complete To-Do List Application
import json
import os

class ToDoList:
    def __init__(self):
        self.tasks = []
        self.filename = "my_tasks.json"
        self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    self.tasks = json.load(file)
                print(f"✅ Loaded {len(self.tasks)} tasks")
            except:
                print("⚠️ Error loading tasks, starting fresh")
                self.tasks = []
        else:
            print("📝 No existing tasks found, starting fresh")
            self.tasks = []
    
    def save_tasks(self):
        """Save tasks to JSON file"""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.tasks, file, indent=4)
            return True
        except:
            print("❌ Error saving tasks")
            return False
    
    def add_task(self):
        """Add a new task"""
        print("\n" + "="*50)
        print("➕ ADD NEW TASK")
        print("="*50)
        
        title = input("📌 Task title: ").strip()
        if not title:
            print("❌ Task title cannot be empty!")
            return
        
        description = input("📝 Description (optional): ").strip()
        priority = input("⭐ Priority (High/Medium/Low) [Medium]: ").strip().capitalize()
        if priority not in ["High", "Medium", "Low"]:
            priority = "Medium"
        
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "priority": priority,
            "completed": False
        }
        
        self.tasks.append(task)
        self.save_tasks()
        print(f"\n✅ Task '{title}' added successfully!")
    
    def view_tasks(self):
        """Display all tasks"""
        print("\n" + "="*50)
        print("📋 YOUR TO-DO LIST")
        print("="*50)
        
        if not self.tasks:
            print("\n🎉 No tasks! Time to relax or add some tasks.")
            return
        
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t["completed"])
        pending = total - completed
        
        print(f"\n📊 Stats: {total} total | ✅ {completed} completed | ⏳ {pending} pending")
        print("-"*50)
        
        for task in self.tasks:
            status = "✅" if task["completed"] else "⭕"
            priority_icon = {
                "High": "🔴",
                "Medium": "🟡",
                "Low": "🟢"
            }.get(task["priority"], "⚪")
            
            print(f"\n{status} [{task['id']}] {priority_icon} {task['title']}")
            if task["description"]:
                print(f"   📝 {task['description']}")
            print(f"   ⭐ Priority: {task['priority']}")
            print("-"*40)
    
    def update_task(self):
        """Modify an existing task"""
        self.view_tasks()
        if not self.tasks:
            return
        
        try:
            task_id = int(input("\n🔄 Enter task ID to update: "))
            task = self._find_task_by_id(task_id)
            
            if not task:
                print("❌ Task not found!")
                return
            
            print(f"\n📝 Updating task: {task['title']}")
            print("(Press Enter to keep current value)")
            
            new_title = input(f"New title [{task['title']}]: ").strip()
            if new_title:
                task['title'] = new_title
            
            new_desc = input(f"New description [{task['description']}]: ").strip()
            if new_desc:
                task['description'] = new_desc
            
            new_priority = input(f"New priority [{task['priority']}]: ").strip().capitalize()
            if new_priority in ["High", "Medium", "Low"]:
                task['priority'] = new_priority
            
            self.save_tasks()
            print("✅ Task updated successfully!")
            
        except ValueError:
            print("❌ Invalid ID! Please enter a number.")
    
    def delete_task(self):
        """Remove a task"""
        self.view_tasks()
        if not self.tasks:
            return
        
        try:
            task_id = int(input("\n🗑️ Enter task ID to delete: "))
            task = self._find_task_by_id(task_id)
            
            if not task:
                print("❌ Task not found!")
                return
            
            print(f"\n⚠️ Are you sure you want to delete: '{task['title']}'?")
            confirm = input("Type 'yes' to confirm: ").lower()
            
            if confirm == 'yes':
                self.tasks = [t for t in self.tasks if t["id"] != task_id]
                for i, task in enumerate(self.tasks, 1):
                    task["id"] = i
                self.save_tasks()
                print("✅ Task deleted successfully!")
            else:
                print("❌ Deletion cancelled")
                
        except ValueError:
            print("❌ Invalid ID! Please enter a number.")
    
    def mark_complete(self):
        """Mark task as completed"""
        pending_tasks = [t for t in self.tasks if not t["completed"]]
        
        if not pending_tasks:
            print("\n🎉 All tasks are completed! Great job!")
            return
        
        print("\n" + "="*50)
        print("✅ MARK TASK AS COMPLETE")
        print("="*50)
        
        for task in pending_tasks:
            print(f"⭕ [{task['id']}] {task['title']}")
        
        try:
            task_id = int(input("\n📌 Enter task ID to mark as complete: "))
            task = self._find_task_by_id(task_id)
            
            if task and not task["completed"]:
                task["completed"] = True
                self.save_tasks()
                print(f"\n🎉 Great job! Completed '{task['title']}'")
            elif task and task["completed"]:
                print("⚠️ Task is already completed!")
            else:
                print("❌ Task not found!")
                
        except ValueError:
            print("❌ Invalid ID! Please enter a number.")
    
    def show_statistics(self):
        """Display detailed statistics"""
        print("\n" + "="*50)
        print("📊 TASK STATISTICS")
        print("="*50)
        
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t["completed"])
        pending = total - completed
        
        priority_counts = {
            "High": sum(1 for t in self.tasks if t["priority"] == "High"),
            "Medium": sum(1 for t in self.tasks if t["priority"] == "Medium"),
            "Low": sum(1 for t in self.tasks if t["priority"] == "Low")
        }
        
        print(f"\n📈 Overall:")
        print(f"   Total tasks: {total}")
        print(f"   ✅ Completed: {completed} ({completed/total*100 if total>0 else 0:.1f}%)")
        print(f"   ⏳ Pending: {pending}")
        
        print(f"\n🎯 By Priority:")
        for priority, count in priority_counts.items():
            icon = "🔴" if priority == "High" else "🟡" if priority == "Medium" else "🟢"
            print(f"   {icon} {priority}: {count}")
        
        completion_rate = (completed / total * 100) if total > 0 else 0
        print(f"\n🏆 Completion Rate: {completion_rate:.1f}%")
        
        if completion_rate == 100 and total > 0:
            print("🎉 Perfect score! You're a productivity master!")
        elif completion_rate >= 75:
            print("🌟 Great progress! Keep going!")
        elif completion_rate >= 50:
            print("👍 Good job! You're halfway there!")
        elif completion_rate > 0:
            print("💪 Keep pushing! You can do it!")
    
    def _find_task_by_id(self, task_id):
        """Helper function to find task by ID"""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def run(self):
        """Main application loop"""
        while True:
            print("\n" + "="*50)
            print("📝 TO-DO LIST MANAGER")
            print("="*50)
            print("1. ➕ Add Task")
            print("2. 👁️ View Tasks")
            print("3. ✏️ Update Task")
            print("4. 🗑️ Delete Task")
            print("5. ✅ Mark as Complete")
            print("6. 📊 Task Statistics")
            print("7. 🚪 Exit")
            print("="*50)
            
            choice = input("\n👉 Choose an option (1-7): ").strip()
            
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.mark_complete()
            elif choice == '6':
                self.show_statistics()
            elif choice == '7':
                print("\n👋 Goodbye! Keep being productive!")
                break
            else:
                print("❌ Invalid option! Please choose 1-7")
            
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    app = ToDoList()
    app.run()