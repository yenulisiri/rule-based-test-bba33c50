import unittest
from unittest.mock import patch, MagicMock
from main import Todo, TodoList, TodoUI

class TestTodo(unittest.TestCase):
    def test_todo_creation_with_title(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.title, "Buy groceries")
        self.assertFalse(todo.is_completed)

    def test_todo_creation_with_title_and_status(self):
        todo = Todo(title="Walk the dog", is_completed=True)
        self.assertEqual(todo.title, "Walk the dog")
        self.assertTrue(todo.is_completed)

    def test_toggle_status(self):
        todo = Todo("Pay bills")
        todo.toggle_status()
        self.assertTrue(todo.is_completed)
        todo.toggle_status()
        self.assertFalse(todo.is_completed)

    def test_get_title(self):
        todo = Todo("Clean the house")
        self.assertEqual(todo.get_title(), "Clean the house")

    def test_get_status(self):
        todo = Todo("Do laundry")
        self.assertFalse(todo.get_status())
        todo.toggle_status()
        self.assertTrue(todo.get_status())

    def test_str_representation_incomplete(self):
        todo = Todo("Read a book")
        self.assertEqual(str(todo), "[ ] Read a book")

    def test_str_representation_complete(self):
        todo = Todo("Write code", is_completed=True)
        self.assertEqual(str(todo), "[] Write code")

class TestTodoList(unittest.TestCase):
    def test_todo_list_creation(self):
        todo_list = TodoList()
        self.assertEqual(todo_list.tasks, [])

    def test_add_task(self):
        todo_list = TodoList()
        todo_list.add_task("Learn Python")
        self.assertEqual(len(todo_list.tasks), 1)
        self.assertEqual(todo_list.tasks[0].title, "Learn Python")
        self.assertFalse(todo_list.tasks[0].is_completed)

    def test_remove_task(self):
        todo_list = TodoList()
        todo_list.add_task("Go to the gym")
        todo_list.remove_task(0)
        self.assertEqual(len(todo_list.tasks), 0)

    def test_remove_task_index_error(self):
        todo_list = TodoList()
        with self.assertRaises(IndexError):
            todo_list.remove_task(0)

    def test_toggle_task_status(self):
        todo_list = TodoList()
        todo_list.add_task("Water plants")
        todo_list.toggle_task_status(0)
        self.assertTrue(todo_list.tasks[0].is_completed)
        todo_list.toggle_task_status(0)
        self.assertFalse(todo_list.tasks[0].is_completed)

    def test_toggle_task_status_index_error(self):
        todo_list = TodoList()
        with self.assertRaises(IndexError):
            todo_list.toggle_task_status(0)

    def test_get_all_tasks(self):
        todo_list = TodoList()
        todo_list.add_task("Walk the dog")
        todo_list.add_task("Buy milk")
        tasks = todo_list.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Walk the dog")
        self.assertEqual(tasks[1].title, "Buy milk")

    def test_get_task(self):
        todo_list = TodoList()
        todo_list.add_task("Pay bills")
        task = todo_list.get_task(0)
        self.assertEqual(task.title, "Pay bills")

    def test_get_task_index_error(self):
        todo_list = TodoList()
        with self.assertRaises(IndexError):
            todo_list.get_task(0)

    def test_is_empty(self):
        todo_list = TodoList()
        self.assertTrue(todo_list.is_empty())
        todo_list.add_task("Grocery shopping")
        self.assertFalse(todo_list.is_empty())

    def test_get_size(self):
        todo_list = TodoList()
        self.assertEqual(todo_list.get_size(), 0)
        todo_list.add_task("Clean the car")
        self.assertEqual(todo_list.get_size(), 1)

class TestTodoUI(unittest.TestCase):
    def setUp(self):
        self.todo_list = TodoList()
        self.todo_ui = TodoUI(self.todo_list)

    @patch('builtins.input', return_value='1')
    def test_get_user_choice_valid(self, mock_input):
        self.assertEqual(self.todo_ui.get_user_choice(), 1)

    @patch('builtins.input', side_effect=['a', '6', '3'])
    @patch('main.TodoUI.display_error')
    def test_get_user_choice_invalid(self, mock_display_error, mock_input):
        self.assertEqual(self.todo_ui.get_user_choice(), 3)
        self.assertEqual(mock_display_error.call_count, 2)

    @patch('builtins.input', return_value='My Task')
    def test_get_task_title_input_valid(self, mock_input):
        self.assertEqual(self.todo_ui.get_task_title_input(), "My Task")

    @patch('builtins.input', side_effect=['', '  ', 'Valid Title'])
    @patch('main.TodoUI.display_error')
    def test_get_task_title_input_invalid(self, mock_display_error, mock_input):
        self.assertEqual(self.todo_ui.get_task_title_input(), "Valid Title")
        self.assertEqual(mock_display_error.call_count, 2)

    @patch('builtins.input', return_value='1')
    def test_get_task_index_input_valid(self, mock_input):
        self.assertEqual(self.todo_ui.get_task_index_input(), 0)

    @patch('builtins.input', side_effect=['a', '2'])
    @patch('main.TodoUI.display_error')
    def test_get_task_index_input_invalid(self, mock_display_error, mock_input):
        self.assertEqual(self.todo_ui.get_task_index_input(), 1)
        self.assertEqual(mock_display_error.call_count, 1)

    @patch('builtins.print')
    def test_display_message(self, mock_print):
        self.todo_ui.display_message("Hello")
        mock_print.assert_called_with("\n[INFO] Hello")

    @patch('builtins.print')
    def test_display_error(self, mock_print):
        self.todo_ui.display_error("Error")
        mock_print.assert_called_with("\n[ERROR] Error")

    @patch('builtins.print')
    def test_display_tasks_empty(self, mock_print):
        self.todo_ui.display_tasks([])
        mock_print.assert_called_with("\n[INFO] No tasks to display.")

    @patch('builtins.print')
    def test_display_tasks_not_empty(self, mock_print):
        self.todo_list.add_task("Task 1")
        self.todo_list.add_task("Task 2")
        self.todo_ui.display_tasks(self.todo_list.get_all_tasks())
        self.assertEqual(mock_print.call_count, 5) # Title, 2 tasks, and two separators

    @patch('builtins.input', side_effect=['1', 'Task Title', '5'])
    @patch('main.TodoUI.display_tasks')
    @patch('main.TodoUI.display_menu')
    @patch('main.TodoUI.display_message')
    def test_run_application_create_and_exit(self, mock_display_message, mock_display_menu, mock_display_tasks, mock_input):
        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.run_application()
        self.assertEqual(cm.exception.code, None) # Check that SystemExit was raised

    @patch('builtins.input', side_effect=['3', '1', '5'])
    @patch('main.TodoUI.display_tasks')
    @patch('main.TodoUI.display_menu')
    @patch('main.TodoUI.display_message')
    def test_run_application_toggle_and_exit(self, mock_display_message, mock_display_menu, mock_display_tasks, mock_input):
       self.todo_list.add_task("Test Task")
       with self.assertRaises(SystemExit) as cm:
           self.todo_ui.run_application()

       self.assertEqual(cm.exception.code, None)

    @patch('builtins.input', side_effect=['4', '1', '5'])
    @patch('main.TodoUI.display_tasks')
    @patch('main.TodoUI.display_menu')
    @patch('main.TodoUI.display_message')
    def test_run_application_remove_and_exit(self, mock_display_message, mock_display_menu, mock_display_tasks, mock_input):
        self.todo_list.add_task("Test Task")

        with self.assertRaises(SystemExit) as cm:
            self.todo_ui.run_application()
        self.assertEqual(cm.exception.code, None)

    @patch('builtins.input', side_effect=['3', '1', '5'])
    @patch('main.TodoUI.display_tasks')
    @patch('main.TodoUI.display_menu')
    @patch('main.TodoUI.display_error')
    def test_run_application_toggle_empty_list(self, mock_display_error, mock_display_menu, mock_display_tasks, mock_input):
       with self.assertRaises(SystemExit) as cm:
           self.todo_ui.run_application()
       self.assertEqual(cm.exception.code, None)
       mock_display_error.assert_called_with("No tasks to toggle.")