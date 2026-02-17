from django.db import models

# Create your models here.
class MySkills(models.Model):
    title = models.CharField(max_length=100, verbose_name='Навык')
    description = models.TextField(verbose_name='Описание навыка')
    image = models.ImageField(upload_to='skills_images/', verbose_name='Изображение навыка')
    tags = models.CharField(max_length=200, verbose_name='Теги навыка')
    level = models.CharField(max_length=100, verbose_name='Уровень владения навыком')

    def __str__(self):
        return self.title