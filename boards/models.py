from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Project(models.Model):
    name=models.CharField(max_length=120)
    description=models.TextField(blank=True)
    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name='owner_projects')
    members=models.ManyToManyField(User,related_name='projects',blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Task(models.Model):
    STATUS_CHOICES=[
        ('TODO','To Do'),
        ('DOING','In Progress'),
        ('DONE','Done'),

    ]
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name='tasks')
    title=models.CharField(max_length=200)
    description=models.TextField(blank=True)
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default='TODO')
    assigned_to=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,related_name='assigned_tasks',blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title

class Comment(models.Model):
    task=models.ForeignKey(Task,on_delete=models.CASCADE,related_name='comments')
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    text=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.author.username
