from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    score = models.IntegerField(verbose_name="Очки", default=0)
    level = models.IntegerField(verbose_name="Уровень", default=1)

    class Meta:  # Добавляем метаданные модели
        verbose_name = "Игрок"  # Название модели в единственном числе
        verbose_name_plural = "Игроки"  # Название во множественном числе

class CustomTask(models.Model):
    text = models.CharField(verbose_name="Название", max_length=200)
    done = models.BooleanField("Статус", default=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks")
