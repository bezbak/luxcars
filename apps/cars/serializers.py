from rest_framework import serializers
from .models import Car, CarImage, Category, Brend


class CarImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarImage
        fields = ("image", "is_main")


class CarDetailSerializer(serializers.ModelSerializer):
    images = CarImageSerializer(many=True)
    category = serializers.StringRelatedField()
    brand = serializers.StringRelatedField()

    class Meta:
        model = Car
        fields = "__all__"


class CarListSerializer(serializers.ModelSerializer):
    brand = serializers.StringRelatedField()
    category = serializers.StringRelatedField()
    main_image = serializers.SerializerMethodField()

    class Meta:
        model = Car
        fields = (
            "id",
            "title",
            "slug",
            "price_per_day",
            "old_price",
            "brand",
            "category",
            "is_sale",
            "main_image",
        )

    def get_main_image(self, obj):
        image = obj.images.filter(is_main=True).first()
        if image:
            return image.image.url
        image = obj.images.first()
        return image.image.url if image else None


class CategorySerializer(serializers.ModelSerializer):
    cars_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ("id", "title", "slug", "cars_count")


class BrandSerializer(serializers.ModelSerializer):
    cars_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Brend
        fields = ("id", "name", "image", "cars_count")
