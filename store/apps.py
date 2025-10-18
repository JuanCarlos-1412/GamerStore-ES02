
from django.apps import AppConfig

class StoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'store'

    def ready(self):
        # Auto-create admin user ES02 / pbe-es-02 after migrations
        from django.db.models.signals import post_migrate
        from django.contrib.auth import get_user_model

        def create_default_superuser(sender, **kwargs):
            User = get_user_model()
            username = 'ES02'
            password = 'pbe-es-02'
            if not User.objects.filter(username=username).exists():
                User.objects.create_superuser(username=username, email='', password=password)

        post_migrate.connect(create_default_superuser, sender=self)
