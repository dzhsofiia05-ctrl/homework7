from django.db import models
# Create your models here.
class MyBaseinfo(models.Model):
    name = models.CharField (max_length=100, verbose_name='Имя')
    email = models.EmailField()
    phone_number = models.CharField(max_length=20, verbose_name='Номер телефона')
    address = models.CharField(max_length=200, verbose_name='Адрес')
    hobby = models.CharField(max_length=100, verbose_name='Хобби')
    professon = models.CharField(max_length=100, verbose_name='Профессия')
    work = models.CharField(max_length=100, verbose_name='Работа')
    
    
    def __str__(self):
        return self.name
    


