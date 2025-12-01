from rest_framework import serializers
from django.db.models import Avg
from reviews.models import Doctor, Review

class ReviewSerializer(serializers.ModelSerializer):

    author = serializers.HiddenField(default=serializers.CurrentUserDefault())

    doctor_id = serializers.PrimaryKeyRelatedField(
        source="doctor", queryset=Doctor.objects.all(), write_only=True
    )
    doctor = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ["id", "doctor_id", "doctor", "author", "author_name",
                  "rating", "text", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_rating(self, value):
        if not (1 <= value <= 5):
            raise serializers.ValidationError("Рейтинг должен быть от 1 до 5.")
        return value