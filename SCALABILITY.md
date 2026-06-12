# Notes

Some ideas if the project gets bigger.

## Adding new features

Each feature is its own Django app. To add something like comments, just:
1. `python manage.py startapp comments`
2. Add it to INSTALLED_APPS in settings.py
3. Add urls in the main urls.py

## Caching with Redis

If the app gets slow, you can add Redis to cache stuff:

```bash
pip install django-redis
```

Then in settings.py:
```python
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379/1",
    }
}
```

## Background jobs

For things like sending emails or generating reports, use Celery:

```bash
pip install celery redis
```

Then create a file tasks/jobs.py:
```python
from celery import shared_task

@shared_task
def do_stuff(task_id):
    # runs in background
    ...
```

## More notes

- Use gunicorn instead of runserver for production
- Can add nginx in front for static files
- PostgreSQL is better than SQLite for production
