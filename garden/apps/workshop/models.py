from django.db import models
from django.utils import timezone


class Workshop(models.Model):
    workshopID=models.BigAutoField(primary_key=True)
    class WorkshopStatus(models.IntegerChoices):
        soon=1,("soon")
        inprogress=2,("inprogress")
        held=3,("held")
        cancelled=4,("cancelled")
    workshop_status=models.IntegerField(choices=WorkshopStatus,default=WorkshopStatus.soon)
    title=models.CharField(max_length=150)
    workshapDate=models.DateTimeField(default=timezone.now)
    instractersName=models.CharField(max_length=100)
    registrationDate=models.DateTimeField(default=timezone.now)
    descriptions=models.TextField()
    venue=models.CharField(max_length=50)
    views=models.IntegerField(default=0)
    def __str__(self):
        return f"{self.title}\t{self.workshapDate}\t{self.venue}\t{self.instractersName}"
class WorkshopGallery(models.Model):
    imageID=models.IntegerField(default="nophoto",primary_key=True)
    imageName=models.CharField(max_length=100)
    workshopID=models.ManyToManyField(Workshop)
    
        
