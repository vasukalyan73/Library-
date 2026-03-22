from django.db import models

# Create your models here.
class vasukalyan(models.Model):
    stdname=models.CharField(max_length=10)
    stdphno=models.IntegerField()

    def __str__(self):
        return f'{self.stdname}the phno is {self.stdphno}'

