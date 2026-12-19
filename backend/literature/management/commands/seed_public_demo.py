"""Create the opt-in shared demo once; never replace existing credentials or records."""
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from literature.public_demo import USERNAME, PASSWORD, GROUP

class Command(BaseCommand):
    help = 'Initialize the explicit MR_PUBLIC_DEMO synthetic research account.'
    @transaction.atomic
    def handle(self, *args, **options):
        if not settings.PUBLIC_DEMO:
            raise CommandError('Set MR_PUBLIC_DEMO=1 to enable the shared synthetic demo.')
        group, _ = Group.objects.get_or_create(name=GROUP)
        user, created = get_user_model().objects.get_or_create(username=USERNAME)
        if not created:
            if user.is_staff or user.is_superuser or not user.groups.filter(pk=group.pk).exists():
                raise CommandError('Reserved demo username belongs to another account; nothing was changed.')
            return
        user.first_name = 'Synthetic'
        user.last_name = 'Researcher'
        user.set_password(PASSWORD)
        user.save()
        user.groups.add(group)
        self.stdout.write('Shared synthetic demo initialized; no literature or personal records were fabricated.')
