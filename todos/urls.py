from django.urls import path

from . import views

# Namespace lets us use names like "todos:index" safely.
app_name = 'todos'

# URL routes for todo app.
urlpatterns = [
    # Home page (list + add task).
    path('', views.index, name='index'),
    # Edit task title/category.
    path('<int:pk>/edit/', views.edit_task, name='edit'),
    # Toggle done/undone status.
    path('<int:pk>/toggle/', views.toggle, name='toggle'),
    # Delete a task.
    path('<int:pk>/delete/', views.delete_task, name='delete'),
]
