from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Author)
admin.site.register(Article)
admin.site.register(Article_Group)
admin.site.register(Gallery)
admin.site.register(Score)

