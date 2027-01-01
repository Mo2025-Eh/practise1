from django.db import models
from django.utils import timezone

class Memory(models.Model):
    memoryID=models.BigAutoField(primary_key=True)
    userID=()
    recording_date=models.DateTimeField(timezone.now)
    memory_text=models.TextField(max_length=200)
    image=models.ImageField(null=True)
    status=models.BooleanField(default=True)
    def __str__(self):
        return f"{self.memory_text}"

class ImageGallery(models.Model):
    imageID=models.BigAutoField(primary_key=True)
    image_name=models.CharField(max_length=100)
    memoryID=models.ManyToManyField(Memory,related_name="memories")
    
