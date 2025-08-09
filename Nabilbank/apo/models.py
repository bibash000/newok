from django.db import models

class Binisha(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return f"{self.name},{self.age} years old"


class Bibash(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    image =  models.ImageField(upload_to='imgs')
    hello= models.ManyToManyField(Binisha,blank=True,null=True)

    def __str__(self):
        return f"{self.name},{self.age} years old"  