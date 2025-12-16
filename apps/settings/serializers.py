from rest_framework import serializers
from .models import Review, Contact


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ("author", "text", "created_at")


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = "__all__"
