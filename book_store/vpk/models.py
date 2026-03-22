from django.db import models

# Create your models here.
class form(models.Model):
    fname = models.CharField(max_length=50)
    ftime = models.IntegerField()
    wpd = models.IntegerField()

    def __str__(self):
        return f'form name is {self.fname} form time is {self.ftime} months water par day is {self.wpd}'
