from django.db import models
from django.contrib.auth.models import User


class Course(models.Model):
    name = models.CharField("Название курса")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"


class Application(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name="Пользователь"
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="Курс")
    desired_start_date = models.DateField("Желаемая дата начала")
    payment_method = models.CharField(
        "Способ оплаты",
        max_length=20,
        choices=[
            ("cash", "Наличными"),
            ("transfer", "Перевод по номеру телефона"),
        ],
    )
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=[
            ("new", "Новая"),
            ("in_progress", "Идет обучение"),
            ("completed", "Обучение завершено"),
        ],
        default="new",
    )
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"

    def has_review(self):
        return hasattr(self, "review")


class Review(models.Model):
    application = models.OneToOneField(
        Application, on_delete=models.CASCADE, verbose_name="Заявка"
    )
    rating = models.IntegerField("Оценка", choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField("Комментарий")  #
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
