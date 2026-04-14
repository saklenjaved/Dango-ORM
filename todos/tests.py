from django.test import Client, TestCase
from django.urls import reverse

from .models import Task


# Beginner-friendly tests for main app features.
class TodoAppTests(TestCase):
    # Home page should load correctly.
    def test_index_page_loads(self):
        response = Client().get(reverse('todos:index'))
        self.assertEqual(response.status_code, 200)

    # User can create a new task by posting form data.
    def test_create_task(self):
        Client().post(reverse('todos:index'), {'title': 'Practice Django'})
        self.assertTrue(Task.objects.filter(title='Practice Django').exists())

    # Toggle endpoint should change done from False to True.
    def test_toggle_task(self):
        task = Task.objects.create(title='Read docs', done=False)
        Client().post(reverse('todos:toggle', args=[task.pk]))
        task.refresh_from_db()
        self.assertTrue(task.done)

    # Delete endpoint should remove task from database.
    def test_delete_task(self):
        task = Task.objects.create(title='Temporary item')
        Client().post(reverse('todos:delete', args=[task.pk]))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
