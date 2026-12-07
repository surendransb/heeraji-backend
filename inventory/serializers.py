from .models import Product, ProductVariant, ProductVariantImage, StockMovement
from rest_framework import serializers


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class ProductVariantSerializer(serializers.ModelSerializer):
    primary_image = serializers.SerializerMethodField()

    class Meta:
        model = ProductVariant
        fields = [
            'id', 'product', 'sku', 'size', 'colour',
            'current_stock', 'low_stock_threshold', 'is_active',
            'created_at', 'updated_at', 'primary_image',
        ]

    def get_primary_image(self, obj):
        try:
            img = obj.images.filter(is_primary=True).first() or obj.images.first()
            if img and img.image:
                request = self.context.get('request')
                if request:
                    return request.build_absolute_uri(img.image.url)
                return img.image.url
        except Exception:
            pass
        return None


class ProductVariantImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariantImage
        fields = "__all__"


class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields = "__all__"
