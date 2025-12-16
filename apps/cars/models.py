from django.db import models
from django.utils.text import slugify
from django.core.validators import FileExtensionValidator

from unidecode import unidecode
# Create your models here.


class Category(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name='Название'
    )

    slug = models.SlugField(
        max_length=20,
        unique=True,
        blank=True,
        verbose_name='Slug - это не пишите'
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            transliterated_title = unidecode(
                self.title)  # Транслитерация в латиницу
            self.slug = slugify(transliterated_title)  # Генерация slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title}"

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Brend(models.Model):
    image = models.FileField(
        upload_to='brend_images/',
        validators=[
            FileExtensionValidator(allowed_extensions=[
                                   'jpg', 'jpeg', 'png', 'webp', 'svg'])
        ],
        verbose_name='Фото бренда',
        blank=True,
        null=True
    )
    name = models.CharField(
        max_length=255,
        verbose_name="Название"
    )

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = 'Бренд'
        verbose_name_plural = 'Бренды'


class Car(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name="cars"
    )

    brand = models.ForeignKey(
        Brend,
        on_delete=models.SET_NULL,
        null=True,
        related_name="cars"
    )

    price_per_day = models.PositiveIntegerField(verbose_name="Цена за день")
    old_price = models.PositiveIntegerField(blank=True, null=True)

    description = models.TextField(verbose_name="Описание")

    year = models.PositiveIntegerField()
    engine = models.CharField(max_length=50)
    drivetrain = models.CharField(max_length=50)
    horsepower = models.PositiveIntegerField()
    transmission = models.CharField(max_length=50)
    engine_volume = models.PositiveIntegerField(help_text="cubic cm")
    acceleration = models.CharField(max_length=20)
    max_speed = models.PositiveIntegerField()
    fuel_type = models.CharField(max_length=50)
    body_color = models.CharField(max_length=50)
    interior_color = models.CharField(max_length=50)
    seats = models.PositiveSmallIntegerField()

    is_sale = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(unidecode(self.title))
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"


class CarImage(models.Model):
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.FileField(
        upload_to="cars/",
        validators=[FileExtensionValidator(
            allowed_extensions=["jpg", "jpeg", "png", "webp", 'svg']
        )]
    )

    is_main = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.car.title} image"
