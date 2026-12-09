from .views import (CountryListApiView,CountryDetailApiView,UserProfileListView,UserProfileDetailView,
                    CityListApiView,CityDetailApiView,ServiceViewSet,
                    HotelListApiView,HotelDetailApiView,HotelImageViewSet,
                    RoomListApiView,RoomDetailApiView,RoomImageViewSet,
                    BookingViewSet,ReviewListApiView,ReviewDetailApiView,
                    ReviewCreateApiView,ReviewUpdateApiView,HotelCreateViewApiView,
                    HotelEditViewApiView,RoomCreateViewApiView,RoomEditViewApiView,RegisterView,LoginView,LogoutView)
from rest_framework import routers
from django.urls import path,include

router = routers.DefaultRouter()

router.register(r'service',ServiceViewSet)
router.register(r'hotel_image',HotelImageViewSet)
router.register(r'room_image',RoomImageViewSet)
router.register(r'booking',BookingViewSet)



urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),

    path('country/', CountryListApiView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailApiView.as_view(), name='country_detail'),
    path('city/', CityListApiView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailApiView.as_view(), name='city_detail'),
    path('hotel/', HotelListApiView.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailApiView.as_view(), name='hotel_detail'),
    path('room/', RoomListApiView.as_view(), name='room_list'),
    path('room/<int:pk>/', RoomDetailApiView.as_view(), name='room_detail'),

    path('review/', ReviewListApiView.as_view(), name='review_list'),
    path('review/<int:pk>/', ReviewDetailApiView.as_view(), name='review_detail'),
    path('review/create/', ReviewCreateApiView.as_view(), name='review_create'),
    path('review/<int:pk>/update/', ReviewUpdateApiView.as_view(), name='review_update'),
    path('user/', UserProfileListView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailView.as_view(), name='user_detail'),
    path('hotel/create/', HotelCreateViewApiView.as_view(), name='hotel_create'),
    path('hotel/<int:pk>/edit/', HotelEditViewApiView.as_view(), name='hotel_edit'),
    path('room/create/', RoomCreateViewApiView.as_view(), name='room_create'),
    path('room/<int:pk>/edit/', RoomEditViewApiView.as_view(), name='room_edit'),



]