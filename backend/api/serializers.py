from rest_framework import serializers
from .models import Category, Product, ProductImage, ProductCharacteristic, Order
from .utils import get_usd_to_kzt_rate

class CategorySerializer(serializers.ModelSerializer):
    """Category serializer"""
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'image', 'is_active', 'products_count', 'created_at', 'updated_at']

    def get_products_count(self, obj):
        # CategoryViewSet annotates the count; a freshly created category has no annotation
        count = getattr(obj, 'products_count', None)
        return obj.products.count() if count is None else count


class ProductCharacteristicSerializer(serializers.ModelSerializer):
    """Product characteristic serializer"""
    class Meta:
        model = ProductCharacteristic
        fields = ['id', 'name', 'value']


class ProductImageSerializer(serializers.ModelSerializer):
    """Product image serializer"""
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'is_main']


class ProductListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for product list (search results, category view)"""
    category_name = serializers.CharField(source='category.name', read_only=True, default=None)
    price_kzt = serializers.SerializerMethodField()
    wholesale_price_kzt = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = [
            'id', 'sku', 'name', 'price_usd', 'price_kzt',
            'wholesale_price_usd', 'wholesale_price_kzt', 'min_wholesale_quantity',
            'main_image', 'category_name', 'category', 'stock_quantity'
        ]
    
    def get_price_kzt(self, obj):
        """Calculate price in KZT based on exchange rate"""
        exchange_rate = get_usd_to_kzt_rate()
        price_kzt = obj.price_usd * exchange_rate
        return round(price_kzt, 2)

    def get_wholesale_price_kzt(self, obj):
        """Calculate wholesale price in KZT based on exchange rate"""
        if obj.wholesale_price_usd is None:
            return None
        exchange_rate = get_usd_to_kzt_rate()
        price_kzt = obj.wholesale_price_usd * exchange_rate
        return round(price_kzt, 2)


class ProductDetailSerializer(serializers.ModelSerializer):
    """Full product serializer with images and characteristics"""
    images = ProductImageSerializer(many=True, read_only=True)
    characteristics = ProductCharacteristicSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True, default=None)
    price_kzt = serializers.SerializerMethodField()
    wholesale_price_kzt = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'sku', 'name', 'description', 'price_usd', 'price_kzt',
            'wholesale_price_usd', 'wholesale_price_kzt', 'min_wholesale_quantity',
            'category', 'category_name', 'source_url',
            'is_active', 'main_image', 'stock_quantity', 'images', 'characteristics',
            'created_at', 'updated_at'
        ]
    
    def get_price_kzt(self, obj):
        exchange_rate = get_usd_to_kzt_rate()
        return round(obj.price_usd * exchange_rate, 2)

    def get_wholesale_price_kzt(self, obj):
        if obj.wholesale_price_usd is None:
            return None
        exchange_rate = get_usd_to_kzt_rate()
        return round(obj.wholesale_price_usd * exchange_rate, 2)


class ProductFilterSerializer(serializers.Serializer):
    """Query parameters that filter the product list"""
    UNCATEGORIZED = ('null', 'none', 'uncategorized', 'without')

    category = serializers.CharField(required=False)
    # max_digits only rejects absurd values such as 1e1000000, which the database cannot take
    price_min = serializers.DecimalField(max_digits=30, decimal_places=None, required=False)
    price_max = serializers.DecimalField(max_digits=30, decimal_places=None, required=False)

    def validate_category(self, value):
        if value in self.UNCATEGORIZED:
            return value
        if value.isascii() and value.isdigit() and len(value) <= 18:
            if Category.objects.filter(id=value).exists():
                return int(value)
        raise serializers.ValidationError(
            f"Must be an existing category ID or one of: {', '.join(self.UNCATEGORIZED)}."
        )


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for admin CRUD operations"""
    characteristics = ProductCharacteristicSerializer(many=True, required=False)
    category_name = serializers.CharField(source='category.name', read_only=True, default=None)
    price_kzt = serializers.SerializerMethodField()
    wholesale_price_kzt = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = [
            'id', 'sku', 'name', 'description', 'price_usd', 'price_kzt',
            'wholesale_price_usd', 'wholesale_price_kzt', 'min_wholesale_quantity',
            'category', 'category_name', 'source_url',
            'is_active', 'main_image', 'stock_quantity', 'characteristics',
            'created_at', 'updated_at'
        ]
    extra_kwargs = {
        'is_active': {'required': False, 'default': True},
        'wholesale_price_usd': {'required': False, 'allow_null': True},
        'min_wholesale_quantity': {'required': False, 'allow_null': True},
        'sku': {'required': False, 'allow_null': True, 'allow_blank': True},
        'source_url': {'required': False, 'allow_null': True, 'allow_blank': True},
        'description': {'required': False, 'allow_null': True, 'allow_blank': True},
        'main_image': {'required': False, 'allow_null': True},
    }

    def get_price_kzt(self, obj):
        exchange_rate = get_usd_to_kzt_rate()
        return round(obj.price_usd * exchange_rate, 2)

    def get_wholesale_price_kzt(self, obj):
        if obj.wholesale_price_usd is None:
            return None
        exchange_rate = get_usd_to_kzt_rate()
        return round(obj.wholesale_price_usd * exchange_rate, 2)

    def create(self, validated_data):
        characteristics_data = validated_data.pop('characteristics', [])
        product = Product.objects.create(**validated_data)
        
        for char_data in characteristics_data:
            ProductCharacteristic.objects.create(product=product, **char_data)
        
        return product

    def update(self, instance, validated_data):
        characteristics_data = validated_data.pop('characteristics', None)
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if characteristics_data is not None:
            instance.characteristics.all().delete()
            for char_data in characteristics_data:
                ProductCharacteristic.objects.create(product=instance, **char_data)

        return instance


class OrderSerializer(serializers.ModelSerializer):
    """Order serializer for customer requests"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_price_usd = serializers.DecimalField(
        source='product.price_usd', max_digits=10, decimal_places=2, read_only=True
    )
    product_price_kzt = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id', 'product', 'product_name', 'product_price_usd', 'product_price_kzt', 'customer_name',
            'customer_email', 'customer_phone', 'customer_message', 'quantity',
            'status', 'created_at', 'updated_at'
        ]
    
    def get_product_price_kzt(self, obj):
        """Calculate price in KZT based on exchange rate"""
        exchange_rate = get_usd_to_kzt_rate()
        price_kzt = obj.product.price_usd * exchange_rate
        return round(price_kzt, 2)


class OrderAdminSerializer(serializers.ModelSerializer):
    """Order serializer for admin (with status management)"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_price_usd = serializers.DecimalField(
        source='product.price_usd', max_digits=10, decimal_places=2, read_only=True
    )
    product_price_kzt = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id', 'product', 'product_name', 'product_price_usd', 'product_price_kzt', 'customer_name',
            'customer_email', 'customer_phone', 'customer_message', 'quantity',
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'product_name', 'product_price_usd', 'product_price_kzt', 'created_at', 'updated_at']
    
    def get_product_price_kzt(self, obj):
        """Calculate price in KZT based on exchange rate"""
        exchange_rate = get_usd_to_kzt_rate()
        price_kzt = obj.product.price_usd * exchange_rate
        return round(price_kzt, 2)
