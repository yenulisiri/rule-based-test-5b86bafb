class Todo:
    def __init__(self, title: str="", done: bool=False):
        self.title = title
        self.done = done
    def __init__(self, title: str):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Todo title cannot be empty.")
        self.title = title.strip()
        self.done = False
    def toggle(self) -> None:
        self.done = not self.done
    def isDone(self) -> bool:
        return self.done
    def getTitle(self) -> str:
        return self.title
    def __str__(self) -> str:
        status = "\u2713" if self.done else "\u25cb"
        return f"[{status}] {self.title}"

class TodoApp:
    def __init__(self, manager: TodoManager=None):
        self.manager = manager
    def __init__(self):
        self.manager = TodoManager()
    def start(self) -> None:
        print("Welcome to Simple Todo App!")
        while True:
            try:
                self.showMenu()
                choice = self.getInput("Enter your choice: ")
                if choice == '5':
                    print("Exiting application. Goodbye!")
                    break
                self.handleUserChoice(choice)
            except KeyboardInterrupt:
                print("\nApplication interrupted. Exiting.")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
            input("Press Enter to continue...")
    def showMenu(self) -> None:
        self.displayTodos()
        print("\n--- Menu ---")
        print(f"Total Todos: {self.manager.getTodoCount()}")
        print("1. Add Todo")
        print("2. Toggle Todo Status")
        print("3. Remove Todo")
        print("4. View All Todos (Refresh)")
        print("5. Exit")
    def getInput(self, prompt: str) -> str:
        return input(prompt).strip()
    def getIntInput(self, prompt: str) -> int:
        while True:
            try:
                value = input(prompt).strip()
                return int(value)
            except ValueError:
                print("Invalid input. Please enter a number.")
    def displayTodos(self) -> None:
        todos = self.manager.getAllTodos()
        if not todos:
            print("\nNo todos found!")
            return
        print("\n--- Your Todos ---")
        for i, todo in enumerate(todos):
            print(f"{i+1}. {todo}")
    def handleUserChoice(self, choice: str) -> None:
        if choice == '1':
            title = self.getInput("Enter todo title: ")
            try:
                self.manager.addTodo(title)
                print("Todo added successfully!")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == '2':
            self.displayTodos()
            if not self.manager.getTodoCount(): return
            index = self.getIntInput("Enter the number of the todo to toggle: ") - 1
            try:
                self.manager.toggleTodo(index)
                print("Todo status toggled successfully!")
            except IndexError as e:
                print(f"Error: {e}")
        elif choice == '3':
            self.displayTodos()
            if not self.manager.getTodoCount(): return
            index = self.getIntInput("Enter the number of the todo to remove: ") - 1
            try:
                self.manager.removeTodo(index)
                print("Todo removed successfully!")
            except IndexError as e:
                print(f"Error: {e}")
        elif choice == '4':
            print("Refreshing todo list...")
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

class TodoManager:
    def __init__(self, todos: List[Todo]=None, * todo : manages=None):
        self.todos = todos
        self.* todo : manages = * todo : manages
    def __init__(self):
        self.todos = []
    def addTodo(self, title: str) -> None:
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty.")
        self.todos.append(Todo(title.strip()))
    def removeTodo(self, index: int) -> None:
        if not (0 <= index < len(self.todos)):
            raise IndexError("Todo index out of bounds.")
        del self.todos[index]
    def toggleTodo(self, index: int) -> None:
        if not (0 <= index < len(self.todos)):
            raise IndexError("Todo index out of bounds.")
        self.todos[index].toggle()
    def getAllTodos(self) -> List[Todo]:
        return list(self.todos)
    def getPendingTodos(self) -> List[Todo]:
        return [todo for todo in self.todos if not todo.isDone()]
    def getTodoCount(self) -> int:
        return len(self.todos)

if __name__ == "__main__":
    todo_manager = TodoManager()
    try:
        todo_app = TodoApp(todo_manager)
    except TypeError:
        todo_app = TodoApp()
    if hasattr(todo_app, 'manager') and getattr(todo_app, 'manager', None) is None:
        setattr(todo_app, 'manager', todo_manager)
    if hasattr(todo_app, 'start') and callable(getattr(todo_app, 'start')):
        todo_app.start()

