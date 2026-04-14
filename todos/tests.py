from django.test import Client, TestCase
from django.urls import reverse

from .models import Category, Task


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

    # User can create a category from category form.
    def test_create_category(self):
        Client().post(reverse('todos:index'), {'category_name': 'Work'})
        self.assertTrue(Category.objects.filter(name='Work').exists())

    # Task can be created with a selected category.
    def test_create_task_with_category(self):
        category = Category.objects.create(name='Study')
        Client().post(
            reverse('todos:index'),
            {'title': 'Read chapter', 'category_id': str(category.pk)},
        )
        task = Task.objects.get(title='Read chapter')
        self.assertEqual(task.category, category)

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

    # Edit page should load for an existing task.
    def test_edit_page_loads(self):
        task = Task.objects.create(title='Old title')
        response = Client().get(reverse('todos:edit', args=[task.pk]))
        self.assertEqual(response.status_code, 200)

    # Edit endpoint should update title and category.
    def test_edit_task_updates_data(self):
        category = Category.objects.create(name='Work')
        task = Task.objects.create(title='Old title')
        Client().post(
            reverse('todos:edit', args=[task.pk]),
            {'title': 'New title', 'category_id': str(category.pk)},
        )
        task.refresh_from_db()
        self.assertEqual(task.title, 'New title')
        self.assertEqual(task.category, category)
