from django.db import models

# Create your models here.
class Task(models.Model):
    title=models.CharField(null=True,blank=True,max_length=25)
    description=models.CharField(null=True,blank=True,max_length=100)
    is_completed=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    deadline=models.DateField(null=True,blank=True)
    def __str__(self):
        return f"{self.title}"