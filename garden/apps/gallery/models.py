from django.db import models
from django.utils import timezone



class LocationImageGallery(models.Model):
    imageGalleryID=models.IntegerField(primary_key=True)
    imagingDate=models.DateTimeField()
    imagName=models.CharField(max_length=50)
    def __str__(self):
        return f"{self.imagName}\t{self.imagingDate}"
    