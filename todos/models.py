from django.db import models


# Task model represents one todo item in database.
class Task(models.Model):
    # Title/text for the task (for example: "Buy milk").
    title = models.CharField(max_length=200)
    # done=False means pending, done=True means completed.
    done = models.BooleanField(default=False)
    # Store date and time when task is created.
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Show pending tasks first, then newest tasks.
        ordering = ['done', '-created_at']

    def __str__(self):
        # Human-readable text shown in admin and shell.
        return self.title
