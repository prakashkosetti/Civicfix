from django.conf import settings
from django.db import models
User = settings.AUTH_USER_MODEL
STATUS = [("pending","Pending"),("in_progress","In progress"),("resolved","Resolved")]
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.name
class Complaint(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    title = models.CharField(max_length=100)
    description = models.TextField()
    photo = models.ImageField(upload_to="complaints/", blank=True)
    location = models.CharField(max_length=200)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    priority = models.CharField(max_length=10, choices=[("low","Low"),("medium","Medium"),("high","High")], default="medium")
    status = models.CharField(max_length=20, choices=STATUS, default="pending")
    supporters = models.ManyToManyField(User, blank=True, related_name="supported")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
class Update(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name="updates")
    by = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS)
    remark = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
