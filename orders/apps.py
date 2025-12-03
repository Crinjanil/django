from django.apps import AppConfig


class OrdersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "orders"

    def ready(self):
        from django.db.models.signals import post_migrate
        from .models import Course

        def create_courses(sender, **kwargs):
            courses = [
                "Основы алгоритмизации и программирования",
                "Основы веб-дизайна",
                "Основы проектирования баз данных",
            ]
            for name in courses:
                Course.objects.get_or_create(name=name)

        post_migrate.connect(create_courses, sender=self)
