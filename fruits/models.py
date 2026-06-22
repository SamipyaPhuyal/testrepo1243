from django.db import models

# Create your models here.
class Apple(models.Model):
    name="Apple"
    quantity=models.IntegerField(default=0)
    rate=models.IntegerField(default=15)
    
    def __str__(self):
        return  self.quantity + self.name + "@"+ str(self.rate)
    