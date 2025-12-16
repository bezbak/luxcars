from django.contrib import admin
from .models import Category, CarImage, Car, Brend
from django.utils.html import format_html


class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1
    fields = ('image', 'is_main', 'image_preview',)
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 80px; max-width: 120px;" />', obj.image.url)
        return ""
    image_preview.short_description = "Preview"

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('title', 'brand', 'category', 'price_per_day', 'main_image_preview')
    inlines = [CarImageInline]
    search_fields = ('title',)
    list_filter = ('brand', 'category')

    def main_image_preview(self, obj):
        main_image = obj.images.filter(is_main=True).first()
        if main_image and main_image.image:
            return format_html('<img src="{}" style="max-height: 80px; max-width: 120px;" />', main_image.image.url)
        return ""
    main_image_preview.short_description = "Main Photo"

@admin.register(CarImage)
class CarImageAdmin(admin.ModelAdmin):
    list_display = ('car', 'is_main', 'image_preview')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 80px; max-width: 120px;" />', obj.image.url)
        return ""
    image_preview.short_description = "Preview"

admin.site.register(Category)
admin.site.register(Brend)