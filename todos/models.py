from django.db import models


# Category model stores labels like Work, Home, Study.
class Category(models.Model):
    # Category name should be unique.
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        # Human-readable value for admin and shell.
        return self.name


# Task model represents one todo item in database.
class Task(models.Model):
    # Title/text for the task (for example: "Buy milk").
    title = models.CharField(max_length=200)
    # done=False means pending, done=True means completed.
    done = models.BooleanField(default=False)
    # Store date and time when task is created.
    created_at = models.DateTimeField(auto_now_add=True)
    # Optional category for organizing tasks.
    # If category is deleted, task remains and category becomes empty.
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    class Meta:
        # Show pending tasks first, then newest tasks.
        ordering = ['done', '-created_at']

    def __str__(self):
        # Human-readable text shown in admin and shell.
        return self.title
