from django.apps import AppConfig


class BorrowConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.borrow'

    def ready(self):
        import apps.borrow.signals
