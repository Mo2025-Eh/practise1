from django.db import models
from django.utils import timezone

# Create your models here.
class Area (models.Model):
   areaId = models.IntegerField(max_length=20)
   title = models.CharField( max_length=50)
   photo = models.ImageField(("no photo.pnj"), upload_to=None, max_length=None)
   visit_day = models.DateTimeField(default=timezone.now)
   rules = models.CharField( max_length=500)
class Visitor(models.Model):   
   STATUS_CHOICE=[
      ('1' ,'GENEL' ),
      ('2','GROUP' ),
      ('3','STUDENT'),
      ('4','FORIEGN')]
   status = models.CharField(choices=STATUS_CHOICE) 
   
   
   
class Ticket(models.Model):
   ticketID = models.IntegerField(max_length=20)
   visitorId=models.ForeignKey(on_delete=models.CASCADE)
   areaId = models.ManyToManyField()
   
   
