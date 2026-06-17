import unittest
from task import Task
class TestTask(unittest.TestCase):
    def test_to_dict(self):
        task = Task("Test Task", completed=True, id=1)
        expected_dict = {
            "id": 1,
            "task_name": "Test Task",
            "completed": True
        }
        self.assertEqual(task.to_dict(), expected_dict)

    def test_from_dict(self):
        data = {
            "id": 2,
            "task_name": "Another Task",
            "completed": False
        }
        task = Task.from_dict(data)
        self.assertEqual(task.id, 2)
        self.assertEqual(task.task_name, "Another Task")
        self.assertEqual(task.completed, False)



    def test_task_creation(self):
    # create Task("buy milk"), assert task_name and completed
        task=Task("buy milk")
        self.assertEqual(task.task_name, "buy milk")
        self.assertEqual(task.completed, False)

    def test_task_str_pending(self):
    # create task, assert str(task) contains "Pending" and task name
        task=Task("buy milk")
        self.assertIn("Pending", str(task))
        self.assertIn("buy milk", str(task))
    def test_task_equality(self):
    # same id = equal, different id = not equal
        task1=Task("buy milk", id=1)
        task2=Task("buy milk", id=1)
        task3=Task("buy milk", id=2)
        self.assertEqual(task1, task2)
        self.assertNotEqual(task1, task3)