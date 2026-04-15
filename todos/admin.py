from django.contrib import admin

from .models import Category, Task


# Register Category model in admin panel.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Enable search by category name.
    search_fields = ('name',)


# Register Task model so it appears in Django admin panel.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # Columns visible in task list page in admin.
    list_display = ('title', 'priority', 'category', 'done', 'created_at')
    # Filter sidebar by completion status and category.
    list_filter = ('done', 'priority', 'category')
    # Enable search by task title.
    search_fields = ('title',)
