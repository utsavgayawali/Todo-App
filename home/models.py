from django.db import models

class Task(models.Model):
    task= models.CharField(max_length=200)
    descriptions=models.TextField()
    

    def __str__(self):
        return self.task
