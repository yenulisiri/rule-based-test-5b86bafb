import unittest
from unittest.mock import patch, MagicMock
from main import Todo, TodoApp, TodoManager
from typing import List

class TestTodo(unittest.TestCase):
    def test_todo_creation_valid_title(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.getTitle(), "Buy groceries")
        self.assertFalse(todo.isDone())

    def test_todo_creation_empty_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            Todo("")

    def test_todo_creation_whitespace_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            Todo("   ")

    def test_todo_toggle(self):
        todo = Todo("Pay bills")
        todo.toggle()
        self.assertTrue(todo.isDone())
        todo.toggle()
        self.assertFalse(todo.isDone())

    def test_todo_is_done(self):
        todo = Todo("Walk the dog")
        self.assertFalse(todo.isDone())
        todo.toggle()
        self.assertTrue(todo.isDone())

    def test_todo_get_title(self):
        todo = Todo("Clean the house")
        self.assertEqual(todo.getTitle(), "Clean the house")

    def test_todo_str_representation_done(self):
        todo = Todo("Water plants")
        todo.toggle()
        self.assertEqual(str(todo), "[\u2713] Water plants")

    def test_todo_str_representation_pending(self):
        todo = Todo("Mow lawn")
        self.assertEqual(str(todo), "[\u25cb] Mow lawn")

class TestTodoManager(unittest.TestCase):
    def setUp(self):
        self.manager = TodoManager()

    def test_add_todo(self):
        self.manager.addTodo("Read a book")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].getTitle(), "Read a book")

    def test_add_todo_empty_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.manager.addTodo("")

    def test_add_todo_whitespace_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.manager.addTodo("   ")

    def test_remove_todo(self):
        self.manager.addTodo("Do laundry")
        self.manager.removeTodo(0)
        self.assertEqual(self.manager.getTodoCount(), 0)

    def test_remove_todo_index_out_of_bounds_raises_index_error(self):
        with self.assertRaises(IndexError):
            self.manager.removeTodo(0)

    def test_toggle_todo(self):
        self.manager.addTodo("Wash car")
        self.manager.toggleTodo(0)
        self.assertTrue(self.manager.getAllTodos()[0].isDone())
        self.manager.toggleTodo(0)
        self.assertFalse(self.manager.getAllTodos()[0].isDone())

    def test_toggle_todo_index_out_of_bounds_raises_index_error(self):
        with self.assertRaises(IndexError):
            self.manager.toggleTodo(0)

    def test_get_all_todos(self):
        self.manager.addTodo("Write tests")
        self.manager.addTodo("Deploy code")
        todos = self.manager.getAllTodos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].getTitle(), "Write tests")
        self.assertEqual(todos[1].getTitle(), "Deploy code")

    def test_get_pending_todos(self):
        self.manager.addTodo("Buy milk")
        self.manager.addTodo("Buy eggs")
        self.manager.toggleTodo(0)
        pending_todos = self.manager.getPendingTodos()
        self.assertEqual(len(pending_todos), 1)
        self.assertEqual(pending_todos[0].getTitle(), "Buy eggs")

    def test_get_todo_count(self):
        self.assertEqual(self.manager.getTodoCount(), 0)
        self.manager.addTodo("Cook dinner")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.manager.addTodo("Set table")
        self.assertEqual(self.manager.getTodoCount(), 2)

class TestTodoApp(unittest.TestCase):
    def setUp(self):
        self.manager = TodoManager()
        self.app = TodoApp(self.manager)

    @patch('builtins.input', side_effect=['1', 'Take out trash', '5'])
    @patch('builtins.print')
    def test_add_todo_through_app(self, mock_print, mock_input):
        self.app.start()
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].getTitle(), "Take out trash")
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['2', '1', '5'])
    @patch('builtins.print')
    def test_toggle_todo_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Clean room")
        self.app.start()
        self.assertTrue(self.manager.getAllTodos()[0].isDone())
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['3', '1', '5'])
    @patch('builtins.print')
    def test_remove_todo_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Do dishes")
        self.app.start()
        self.assertEqual(self.manager.getTodoCount(), 0)
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['4', '5'])
    @patch('builtins.print')
    def test_view_todos_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Study")
        self.app.start()
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['5'])
    @patch('builtins.print')
    def test_exit_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Exiting application. Goodbye!")

    @patch('builtins.input', side_effect=['1', '', '5'])
    @patch('builtins.print')
    def test_add_todo_empty_title_through_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Error: Todo title cannot be empty.")

    @patch('builtins.input', side_effect=['2', '10', '5'])
    @patch('builtins.print')
    def test_toggle_todo_index_out_of_range_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Something")
        self.app.start()
        mock_print.assert_called_with("Error: Todo index out of bounds.")

    @patch('builtins.input', side_effect=['3', '10', '5'])
    @patch('builtins.print')
    def test_remove_todo_index_out_of_range_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Something")
        self.app.start()
        mock_print.assert_called_with("Error: Todo index out of bounds.")

    @patch('builtins.input', side_effect=['invalid', '5'])
    @patch('builtins.print')
    def test_invalid_menu_choice_through_app(self, mock_print, mock_input):
        self.app.start()
        mock_print.assert_called_with("Invalid choice. Please enter a number between 1 and 5.")

    @patch('builtins.input', side_effect=['2', 'invalid', '5'])
    @patch('builtins.print')
    def test_invalid_int_input_through_app(self, mock_print, mock_input):
        self.manager.addTodo("Test")
        self.app.start()
        mock_print.assert_called_with("Invalid input. Please enter a number.")