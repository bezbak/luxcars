from django.db import models
from django.core.validators import FileExtensionValidator
from ckeditor.fields import RichTextField
# Create your models here.


class Main(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Название машины"
    )
    image = models.FileField(
        upload_to='brend_images/',
        validators=[
            FileExtensionValidator(allowed_extensions=[
                                   'jpg', 'jpeg', 'png', 'webp', 'svg'])
        ],
        verbose_name='Фото профиля',
        blank=True,
        null=True
    )
    about_us = models.TextField(
        verbose_name='Тест о нас'
    )


class UniqueText(models.Model):
    title = models.CharField(
        max_length=50,
        verbose_name='Заголовок уникальности'
    )
    desc = models.CharField(
        max_length=250,
        verbose_name='Текст уникальности'
    )


class Review(models.Model):
    author = models.CharField(max_length=100, verbose_name="Автор")
    text = models.TextField(verbose_name="Отзыв")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.author

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'


class Contact(models.Model):
    address = models.CharField(max_length=255, verbose_name="Адрес")
    phone = models.CharField(max_length=50, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'


class PageContent(models.Model):
    PAGE_CHOICES = [
        ('about', 'About'),
        ('contacts', 'Contacts'),
    ]
    page = models.CharField(max_length=20, choices=PAGE_CHOICES, unique=True, verbose_name="Страница")
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    history = RichTextField(blank=True, verbose_name="История")
    mission = RichTextField(blank=True, verbose_name="Миссия")
    address = models.CharField(max_length=255, blank=True, verbose_name="Адрес")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Телефон")
    email = models.EmailField(blank=True, verbose_name="Email")
    additional_info = RichTextField(blank=True, verbose_name="Дополнительная информация")

    def __str__(self):
        return f"{self.get_page_display()}"

    class Meta:
        verbose_name = "Контент страницы"
        verbose_name_plural = "Контент страниц"
