from django.db import models

class Coffee(models.Model):
    image = models.ImageField(upload_to='coffee_img')
    title = models.CharField(max_length=200)
    text = models.TextField()
    price = models.FloatField()

    @property
    def imageURL(self):
        if self.image:
            return self.image.url
        return None
    
    def __str__(self):
        return f"{self.title} - {self.price}"





