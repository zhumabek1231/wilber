from django.urls import path,include
from rest_framework import routers


from .views import (UserProfileViewSet,
                    ProductListAPIView,
                    ProductDetailAPIView, ProductImageViewSet, ReviewViewSet,
                    CartViewSet, CartItemViewSet, CategoryListAPIView, CategoryDetailAPIView,
                   SubCategoryListAPIView,SubCategoryDetailAPIView,RegisterView,LogoutView ,LoginView
                   )


router = routers.SimpleRouter()

router.register(r'users', UserProfileViewSet)



router.register(r'product-images', ProductImageViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'carts', CartViewSet)
router.register(r'cart-items', CartItemViewSet)


urlpatterns  = [
    path( '',include(router.urls) ),
    path( 'product/',ProductListAPIView.as_view(),name='product_list'),
    path( 'product/<int:pk>/',ProductDetailAPIView.as_view(),name='product_detail'),
    path( 'category/',CategoryListAPIView.as_view(),name='category_list'),
    path( 'category/<int:pk>/',CategoryDetailAPIView .as_view(),name='category_detail'),
    path( 'subcategory/',SubCategoryListAPIView.as_view() ,name='subcategory_list'),
    path( 'subcategory/<int:pk>/',SubCategoryDetailAPIView.as_view(),name='subcategory_detail'),
    path( 'register/',RegisterView.as_view() ,name='register'),
    path( 'logout/',LogoutView.as_view() ,name='logout'),
    path('login/',LoginView.as_view(),name='login')


]