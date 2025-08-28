from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length = 28)
    def __str__(self):
     return self.name

class Tag(models.Model):
    name = models.CharField(max_length=28)
    
class Product(models.Model):
    category = models.ForeignKey(Category, null=True, on_delete=models.PROTECT)
    tags = models.ManyToManyField(Tag, blank=True)
    name = models.CharField(max_length = 50)
    stock = models.IntegerField()
    price = models.DecimalField(decimal_places=2, max_digits=6)
    description = models.TextField()
    image = models.URLField(null=True, blank=True, max_length=500)
    def __str__(self):
        return self.name        

   