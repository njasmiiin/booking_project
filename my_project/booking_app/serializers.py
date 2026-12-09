from rest_framework import serializers
from .models import (Country,UserProfile,City,
                     Service,Hotel,HotelImage,Room,RoomImage,Booking,Review)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password','age')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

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

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']

class CountryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name','country_image']



class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','first_name','last_name','role']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'



class UserProfileReviewSerializer(serializers.ModelSerializer):
    country = CountryNameSerializer()
    class Meta:
        model = UserProfile
        fields = ['username','user_image','country']



class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name']


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id','city_name','city_image']

class CityNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'

class ServiceNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name','service_image']


class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_image']

class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'


class HotelListSerializer(serializers.ModelSerializer):
    city = CityNameSerializer()
    country = CountryListSerializer()
    photo_hotel = HotelImageSerializer(read_only=True, many=True)
    avg_rating = serializers.SerializerMethodField()
    count_review = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id','photo_hotel','hotel_name','city','country',
                  'hotel_star','street','avg_rating','count_review']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_review(self, obj):
        return obj.get_count_review()



class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id','room_type','hotel_number',
                  'room_status','price','max_guest','room_descriptions']



class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['room_image']

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'



class RoomDetailSerializer(serializers.ModelSerializer):
    room_image = RoomImageSerializer(read_only=True,many=True)
    class Meta:
        model = Room
        fields = ['room_type','hotel_number','room_descriptions','room_image']


class ReviewListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id','user','text']


class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileReviewSerializer()
    class Meta:
        model = Review
        fields = '__all__'



class ReviewDetailSerializer(serializers.ModelSerializer):
    user = UserProfileReviewSerializer()
    created_date = serializers.DateTimeField(format='%Y-%M-%d')
    class Meta:
        model = Review
        fields = ['id','user','text','rating','created_date']



class HotelDetailSerializer(serializers.ModelSerializer):
    city = CityNameSerializer()
    country = CountryListSerializer()
    photo_hotel = HotelImageSerializer(read_only=True, many=True)
    service = ServiceNameSerializer(many=True,read_only=True)
    owner = UserProfileNameSerializer()
    room_hotel = RoomListSerializer(many=True,read_only=True)
    review_hotels = ReviewListSerializer(read_only=True, many=True)
    avg_rating = serializers.SerializerMethodField()
    count_review = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['photo_hotel','hotel_name','city','country','hotel_star',
                  'postal_index','street','service','descriptions','owner',
                  'room_hotel','review_hotels','avg_rating','count_review']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_review(self, obj):
        return obj.get_count_review()


class CityDetailSerializer(serializers.ModelSerializer):
    city_hotels = HotelListSerializer(many=True,read_only=True)
    class Meta:
        model = City
        fields = ['city_name','city_image','city_hotels']



class CountryDetailSerializer(serializers.ModelSerializer):
    city_hotels = HotelListSerializer(many=True,read_only=True)
    class Meta:
        model = Country
        fields = ['country_name','city_hotels']


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
