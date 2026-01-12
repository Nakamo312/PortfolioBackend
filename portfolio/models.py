from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import  get_user_model

class Project(models.Model):
    owner = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='projects', null=True)
    name = models.CharField(max_length=50)
    description = models.TextField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    source_url = models.URLField(blank=True, null=True)
    demo_url = models.URLField(blank=True, null=True)
    def __str__(self):
        return f"name: {self.name}"



class Portfolio(models.Model):
    user = models.OneToOneField(get_user_model(), on_delete=models.CASCADE, related_name = "portfolio")
    fullname = models.CharField(max_length=100)
    contacts = models.EmailField()
    about = models.TextField()
    avatar = models.URLField(null=True)
    project = models.ManyToManyField(Project,
                        through='ProjectInPortfolio',
                        related_name='portfolios')
    created_at = models.DateTimeField(auto_now=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"fullname: {self.fullname}"

    

class ProjectInPortfolio(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE)

