from django.db import models
from django.utils import timezone

class Author(models.Model):
    name = models.CharField(max_length=50)
    family = models.CharField(max_length=50)
    age = models.IntegerField(default=20)
    is_active = models.BooleanField(default=True)
    register_date=models.DateTimeField(timezone.now)
    email = models.EmailField(max_length=100)
    phone_number=models.IntegerField()
def __str__(self):
    return f"{self.name}\t{self.family}\t{self.age}"
        
        
class Article_Group(models.Model):
    class Group(models.IntegerChoices):
        research = 1 , ("research")
        scienctific = 2 ,("scienctific")
        educational = 3 , ("educational")
    title=models.CharField(max_length=50)
    group = models.IntegerField(choices=Group,default=Group.research)
class Article(models.Model):
    authorId=models.ForeignKey(Author,on_delete=models.CASCADE)
    articleID = models.IntegerField(default=100)
    article_groupId= models.ForeignKey(Article_Group ,on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    image = models.ImageField(null=True)
    summary= models.TextField(max_length=300)
    keyword=models.CharField(max_length=150)
    publicated_date = models.DateTimeField(timezone.now)
    last_edited_date = models.DateTimeField(timezone.now)
    is_active=models.BooleanField(default=True)
    views=models.IntegerField()
    def __str__(self):
        return f"{self.title}\t{self.keyword}"
    
class Gallery(models.Model):
    imageID=models.IntegerField()
    imageName=models.CharField(max_length=50)
    articleID=models.ForeignKey(Article, on_delete=models.CASCADE)  

class Score(models.Model):
    scoreID=models.IntegerField()
    articleId=models.ManyToManyField(Article)




    
    


