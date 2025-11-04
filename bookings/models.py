from django.db import models

class Consultant(models.Model):
    SPECIALIZATION_CHOICES = [
        ('psychology', 'Психология'),
        ('law', 'Юриспруденция'),
        ('medicine', 'Медицина'),
        ('finance', 'Финансы'),
        ('education', 'Образование'),
        ('beauty', 'Сфера красоты')
    ]

    name = models.CharField(max_length=50, verbose_name='Имя')
    last_name = models.CharField(max_length=50, verbose_name='Фамилия')
    last_name_2 = models.CharField(max_length=50, verbose_name='Отчетсво')
    email = models.EmailField(verbose_name='Email')
    specializations = models.CharField(max_length=50, verbose_name='Специализация', choices=SPECIALIZATION_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    service_sector = models.CharField(max_length=50, verbose_name='Сфера услуг')

