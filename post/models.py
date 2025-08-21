from django.db import models
class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='post/images/')
    def __str__(self):
        return self.title
    class Meta:
        ordering = ['-date']