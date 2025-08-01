from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
import uuid
# Create your models here.


class UserProfile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    timezone = models.CharField(max_length=50, default='UTC')
    THEME_CHOICES = [
        ('light', 'Light'),
        ('dark', 'Dark'),
        ('auto', 'Auto'),
    ]

    theme_preference = models.CharField(
        max_length=20,
        choices=THEME_CHOICES,
        default='light'
    )
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('es', 'Spanish'),
        ('sw', 'Kiswahili')
    ]
    language = models.CharField(
        max_length=10,
        choices=LANGUAGE_CHOICES,
        default= 'en'
    )
    email_notifications = models.BooleanField(default=True)
    push_notifications = models.BooleanField(default=True)
    reminder_notifications = models.BooleanField(default=True)
    daily_summary = models.BooleanField(default=False)
    
    # Mobile specific settings
    biometric_auth = models.BooleanField(default=False)
    auto_sync = models.BooleanField(default=True)
    offline_mode = models.BooleanField(default=True)
    
    # Productivity settings
    work_hours_start = models.TimeField(null=True, blank=True)
    work_hours_end = models.TimeField(null=True, blank=True)
    default_task_duration = models.PositiveIntegerField(default=30, help_text="Default task duration in minutes")
    
    # Device tokens for push notifications
    fcm_token = models.TextField(blank=True, null=True)  # Firebase Cloud Messaging
    apns_token = models.TextField(blank=True, null=True)  # Apple Push Notification Service
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

def save_user_profile(sender, instance, **kwargs):
    instance.userprofile.save()