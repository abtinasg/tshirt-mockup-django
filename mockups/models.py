from django.db import models
import uuid

class Mockup(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    text = models.CharField(max_length=200)
    font = models.CharField(max_length=50, blank=True, null=True)
    text_color = models.CharField(max_length=10, blank=True, null=True)
    shirt_color = models.CharField(max_length=20, blank=True, null=True)
    image = models.ImageField(upload_to='mockups/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.text} ({self.shirt_color})"
