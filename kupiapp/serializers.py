from .models import  *
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProFile
        fields = ( 'first_name', 'last_name','password','phone_namber')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProFile.objects.create_user(**validated_data)
        return user



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProFile
        fields = '__all__'

class UserProfileReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProFile
        fields = ['first_name','last_name']

class SubCategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id','sub_category_name']


class CategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_image','category_name',]

class CategoryDetailSerializers(serializers.ModelSerializer):
    subcategory_list = SubCategoryListSerializers(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['category_name','subcategory_list']

class SubCategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id','sub_category_name']



class ProductImageSerializers( serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']


class ProductListSerializers(serializers.ModelSerializer):
    created_date = serializers.DateField(format='%d-%m-%Y')
    product_photos = ProductImageSerializers(read_only=True, many=True)

    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id',
            'product_name',
            'product_photos',
            'price',
            'product_type',
            'avg_rating',
            'count_people',
            'created_date'
        ]

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()


class SubCategoryDetailSerializers(serializers.ModelSerializer):
    products = ProductListSerializers (many =True,read_only=True)
    class Meta:
        model = SubCategory
        fields = ['sub_category_name','products']


class ReviewSerializers(serializers.ModelSerializer):
    created_date = serializers.DateField(format='%d-%m-%Y')
    user = UserProfileReviewSerializers()
    class Meta:
        model = Review
        fields = ['text','stars',"created_date",'user']


class ProductDetailSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y')
    subcategory = SubCategoryListSerializers()
    product_photos= ProductImageSerializers(many=True ,read_only= True)
    product_reviews = ReviewSerializers  (many=True ,read_only= True)
    class Meta:
        model = Product
        fields = ['id','product_name',"product_photos",
                  'price','article_namber','created_date',
                  'subcategory','product_type','discription','video','product_reviews']

class CartItemSerializers(serializers.ModelSerializer):
    total_price=serializers.SerializerMethodField()
    class Meta:
        model = CartItem
        fields = '__all__'
    def get_total_price (self,obj):
        return obj.get_total_price()

class CartSerializers(serializers.ModelSerializer):
    items = CartItemSerializers (many=True,read_only=True)
    class Meta:
        model = Cart
        fields = '__all__'





class CartItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'