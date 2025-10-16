from django.db import models

# Create your models here.
class Staff(models.Model):
    sid=models.CharField(max_length=10)
    name=models.CharField(max_length=10)
    phone=models.IntegerField()
    email=models.EmailField()
    age=models.IntegerField()
    dept=models.CharField(max_length=10)

    def __str__(self):
        return self.dept+" "+self.name
