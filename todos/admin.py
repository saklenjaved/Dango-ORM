from django.contrib import admin

from .models import Task


# Register Task model so it appears in Django admin panel.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # Columns visible in task list page in admin.
    list_display = ('title', 'done', 'created_at')
    # Filter sidebar by completion status.
    list_filter = ('done',)
    # Enable search by task title.
    search_fields = ('title',)
