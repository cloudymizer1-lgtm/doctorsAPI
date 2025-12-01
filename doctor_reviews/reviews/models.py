from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Doctor(models.Model):
    first_name  = models.CharField(max_length=100)
    last_name   = models.CharField(max_length=100)
    specialty   = models.CharField(max_length=200, blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Review(models.Model):
    doctor     = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="reviews")
    author     = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    author_name= models.CharField(max_length=100, blank=True)
    rating     = models.PositiveSmallIntegerField()
    text       = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "author", "text"],
                name="uniq_review_per_author_text_for_doctor",
            )
        ]

    def __str__(self):
        return f"Review({self.rating}) for {self.doctor}"