# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "System shall accept non-empty string input for todo title.",
      "System shall create a new todo item with \"incomplete\" status by default.",
      "System shall add the new todo to the internal collection.",
      "System shall provide confirmation message upon successful creation.",
      "System shall reject empty or whitespace-only titles.",
      "System shall display all todos in indexed list format.",
      "System shall show completion status using visual indicators (\u2713 for done, \u25cb for pending).",
      "System shall display \"No todos found!\" when list is empty.",
      "System shall show index numbers for each todo item.",
      "System shall display current todos before allowing selection.",
      "System shall accept valid index input for todo selection.",
      "System shall toggle completion status (done \u2194 pending).",
      "System shall provide confirmation message after status change.",
      "System shall validate index bounds and reject invalid indices.",
      "System shall handle empty todo list gracefully.",
      "System shall accept valid index input for todo removal.",
      "System shall permanently remove selected todo from collection.",
      "System shall provide confirmation message after removal.",
      "System shall display numbered menu options (1-5).",
      "System shall show current todo count in menu.",
      "System shall accept valid menu selections (1-5).",
      "System shall execute corresponding feature based on selection.",
      "System shall handle invalid menu selections with error messages.",
      "System shall provide exit option (option 5).",
      "System shall handle keyboard interrupt (Ctrl+C) gracefully."
    ],
    "non_functional_requirements": [
      "Application shall respond to user input within 1 second.",
      "Memory usage shall not exceed 50MB during normal operation.",
      "Application startup time shall be under 3 seconds.",
      "Menu options shall be clearly labeled and numbered.",
      "Error messages shall be descriptive and user-friendly.",
      "Visual status indicators shall be intuitive (\u2713 for complete, \u25cb for incomplete).",
      "Application shall provide clear confirmation messages for all actions.",
      "Application shall handle invalid input without crashing.",
      "Application shall gracefully handle keyboard interrupts.",
      "Application shall validate all user inputs before processing.",
      "Code shall follow object-oriented design principles.",
      "Classes shall have single responsibility.",
      "Methods shall be well-documented with clear interfaces."
    ],
    "constraints": [
      "Console-based application only.",
      "Single-user system (no multi-user support).",
      "No persistent storage (data lost on application exit).",
      "No network connectivity required."
    ],
    "uml_entities": [
      {
        "name": "Todo",
        "attributes": [
          "title: String",
          "done: Boolean"
        ],
        "methods": [
          "__init__(title)",
          "toggle()",
          "isDone()",
          "getTitle()",
          "__str__()"
        ]
      },
      {
        "name": "TodoManager",
        "attributes": [
          "todos: List<Todo>"
        ],
        "methods": [
          "__init__()",
          "addTodo(title)",
          "removeTodo(index)",
          "toggleTodo(index)",
          "getAllTodos()",
          "getPendingTodos()",
          "getTodoCount()"
        ]
      },
      {
        "name": "TodoApp",
        "attributes": [
          "manager: TodoManager"
        ],
        "methods": [
          "__init__()",
          "start()",
          "showMenu()",
          "getInput(prompt)",
          "getIntInput(prompt)",
          "displayTodos()",
          "handleUserChoice(choice)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "TodoManager",
        "to": "Todo",
        "type": "composition",
        "label": "manages"
      },
      {
        "from": "TodoApp",
        "to": "TodoManager",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "TodoApp",
          "type": "boundary"
        },
        {
          "name": "TodoManager",
          "type": "control"
        },
        {
          "name": "Todo",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "TodoApp",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "TodoApp",
          "to": "TodoApp",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "TodoApp",
          "message": "select '1' (Add Todo)"
        },
        {
          "order": 4,
          "from": "TodoApp",
          "to": "TodoApp",
          "message": "display \"Enter todo title: \""
        },
        {
          "order": 5,
          "from": "User",
          "to": "TodoApp",
          "message": "enter todo title (e.g., \"Walk the dog\")"
        },
        {
          "order": 6,
          "from": "TodoApp",
          "to": "TodoApp",
          "message": "validate input"
        },
        {
          "order": 7,
          "from": "TodoApp",
          "to": "TodoManager",
          "message": "addTodo(\"Walk the dog\")"
        },
        {
          "order": 8,
          "from": "TodoManager",
          "to": "Todo",
          "message": "__init__(\"Walk the dog\")"
        },
        {
          "order": 9,
          "from": "TodoManager",
          "to": "TodoManager",
          "message": "Add Todo to list"
        },
        {
          "order": 10,
          "from": "TodoManager",
          "to": "TodoApp",
          "message": "success"
        },
        {
          "order": 11,
          "from": "TodoApp",
          "to": "User",
          "message": "\"Todo added successfully!\""
        },
        {
          "order": 12,
          "from": "TodoApp",
          "to": "TodoApp",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "Individual User",
          "alias": "User"
        }
      ],
      "system_boundary": {
        "name": "Simple Todo List Application",
        "use_cases": [
          {
            "name": "Add Todo",
            "alias": "UC1"
          },
          {
            "name": "View All Todos",
            "alias": "UC2"
          },
          {
            "name": "Toggle Todo Status",
            "alias": "UC3"
          },
          {
            "name": "Remove Todo",
            "alias": "UC4"
          },
          {
            "name": "Navigate Menu",
            "alias": "UC5"
          }
        ]
      },
      "associations": [
        {
          "from": "User",
          "to": "UC1"
        },
        {
          "from": "User",
          "to": "UC2"
        },
        {
          "from": "User",
          "to": "UC3"
        },
        {
          "from": "User",
          "to": "UC4"
        },
        {
          "from": "User",
          "to": "UC5"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-5b86bafb/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-5b86bafb/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
