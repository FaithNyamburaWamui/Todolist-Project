from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
from category.models import Category
from django.contrib.auth.models import User
import uuid

# Create your models here.

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('CRITICAL', 'Critical'),
    ]

    STATUS_CHOICES = [
        ('TODO', 'To Do'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
    completed = models.BooleanField(default=False)
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='MEDIUM'
    )
    due_date = models.DateTimeField(blank=True, null=True)
    start_date = models.DateTimeField(blank=True, null=True)
    completed_at = models.DateTimeField(blank=True, null=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tasks'
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    parent_task = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='subtasks')  # Subtasks
    
    # Additional fields for mobile
    estimated_duration = models.PositiveIntegerField(null=True, blank=True, help_text="Estimated duration in minutes")
    actual_duration = models.PositiveIntegerField(null=True, blank=True, help_text="Actual duration in minutes")
    location = models.CharField(max_length=255, blank=True, null=True)  # Location-based reminders
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    # Sync and offline support
    is_synced = models.BooleanField(default=True)
    local_id = models.CharField(max_length=100, blank=True, null=True)  # For offline creation
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['user', 'due_date']),
            models.Index(fields=['user', '-created_at']),
        ]


    def __str__(self):
        return f"{self.user.username} - {self.title}"
    
    @property
    def is_overdue(self):
        if self.due_date and not self.completed:
            return self.due_date < timezone.now()
        return False
    
    @property
    def is_due_this_week(self):
        if self.due_date:
            today = timezone.now().date()
            week_end = today + timezone.timedelta(days=7)
            return today <= self.due_date.date() <= week_end
        return False

    def mark_complete(self):
        self.status = 'COMPLETED'
        self.completed = True
        self.completed_at = timezone.now()
        self.save()

    def mark_incomplete(self):
        self.status = 'TODO'
        self.completed = False
        self.completed_at = None
        self.save()
    
    def start_task(self):
        self.status = 'IN_PROGRESS'
        if not self.start_date:
            self.start_date = timezone.now()
        self.save()

