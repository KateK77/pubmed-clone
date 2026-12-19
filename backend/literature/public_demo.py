"""Explicitly enabled shared synthetic research account."""
from django.conf import settings
from django.contrib.auth import get_user_model
USERNAME = 'public_demo_researcher'
PASSWORD = 'MedResearch-Demo-2026!'
GROUP = 'MedResearch public demonstration'

def accounts():
    if not settings.PUBLIC_DEMO:
        return []
    if not get_user_model().objects.filter(username=USERNAME, is_active=True, is_staff=False, is_superuser=False, groups__name=GROUP).exists():
        return []
    return [{'username': USERNAME, 'label': 'Researcher', 'password': PASSWORD}]

def is_shared(user):
    return settings.PUBLIC_DEMO and user.username == USERNAME and user.groups.filter(name=GROUP).exists()
