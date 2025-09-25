from django.db import models

# Create your models here.
class genQrModel(models.Model):
    name = models.CharField(max_length=20)
    email = models.CharField(max_length=100)
    start = models.CharField(max_length=20)
    destination = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.email}"
    
from django.db import models


