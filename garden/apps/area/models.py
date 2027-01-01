from django.db import models
from django.utils import timezone


# Create your models here.
class Area (models.Model):
   areaId = models.IntegerField(primary_key=True)
   title = models.CharField( max_length=50)
   photo = models.ImageField( null=True,verbose_name='عکس',blank=True)
   visit_day = models.DateTimeField(default=timezone.now)
   rules = models.CharField( max_length=500)
   def __str__(self):
      return f"{self.title}"
class Visitor(models.Model): 
   visitorID=models.IntegerField()
   class VisitorStatus(models.IntegerChoices):
      genel= 1 , ("Genel")
      group = 2 , ("Group")
      student = 3 , ("student")
      foreign = 4 , ("Foreign")
   status = models.IntegerField(choices=VisitorStatus,default=VisitorStatus.genel) 
    
class Ticket(models.Model):
   ticketID = models.IntegerField()
   areaId = models.ManyToManyField(Area)
   price= models.IntegerField(verbose_name="قیمت")
   visitorID=models.ForeignKey(Visitor,on_delete=models.CASCADE)
   
   
   
