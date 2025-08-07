from django.db import models
from django.contrib.auth.models import User

class Todo(models.Model):
    slno = models.AutoField(auto_created=True,primary_key=True)
    title = models.CharField(max_length=25)
    date = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=False,blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
