from django.db import models

class Car(models.Model):
    brand = models.CharField(max_length=100, verbose_name="Марка")
    model = models.CharField(max_length=100, verbose_name="Модель")
    year = models.IntegerField(verbose_name="Год выпуска")
    body_type = models.CharField(max_length=50, verbose_name="Тип кузова")
    engine_volume = models.FloatField(verbose_name="Объем двигателя")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")

