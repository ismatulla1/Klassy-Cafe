from django.db import models

class HomePages(models.Model):
    name = models.CharField(max_length=50)
    

    def __str__(self):
        return self.name
    

class AboutPages(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    images = models.FileField(upload_to='about_images')

    def __str__(self):
        return self.title
    

class Menu(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    images = models.FileField(upload_to='menu_images')
    price = models.PositiveIntegerField()

    def __str__(self):
        return self.name
    
    
class Chefs(models.Model):
    name = models.CharField(max_length=50)
    profession = models.CharField(max_length=100)
    images = models.FileField(upload_to='chefs_images')

    def __str__(self):
        return self.name
    
    

    