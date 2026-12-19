import pytest
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import Client
from literature.public_demo import USERNAME, PASSWORD, GROUP

@pytest.mark.django_db
def test_public_demo_opt_in_idempotence_and_collision(settings):
    settings.PUBLIC_DEMO = False
    with pytest.raises(CommandError):
        call_command('seed_public_demo')
    assert Client().get('/api/session/').json()['demo_accounts'] == []
    settings.PUBLIC_DEMO = True
    call_command('seed_public_demo')
    user = get_user_model().objects.get(username=USERNAME)
    original = user.password
    user.first_name = 'Preserved visitor edit'
    user.save()
    call_command('seed_public_demo')
    user.refresh_from_db()
    assert user.password == original and user.first_name == 'Preserved visitor edit'
    user.groups.clear()
    with pytest.raises(CommandError):
        call_command('seed_public_demo')
    user.refresh_from_db()
    assert user.password == original and not user.groups.filter(name=GROUP).exists()

@pytest.mark.django_db
def test_shortcut_uses_normal_csrf_login_and_protects_shared_profile(settings):
    settings.PUBLIC_DEMO = True
    call_command('seed_public_demo')
    client = Client(enforce_csrf_checks=True)
    payload = {'username':USERNAME,'password':PASSWORD}
    assert client.post('/api/auth/login/',payload,content_type='application/json').status_code == 403
    response = client.get('/api/session/')
    assert response.json()['demo_accounts'][0]['username'] == USERNAME
    token = client.cookies[settings.CSRF_COOKIE_NAME].value
    response = client.post('/api/auth/login/',payload,content_type='application/json',HTTP_X_CSRFTOKEN=token)
    assert response.status_code == 200 and response.json()['user']['username'] == USERNAME
    token = client.cookies[settings.CSRF_COOKIE_NAME].value
    assert client.patch('/api/profile/',{'email':'changed@example.test'},content_type='application/json',HTTP_X_CSRFTOKEN=token).status_code == 403
    assert client.get('/api/collections/').status_code == 200
