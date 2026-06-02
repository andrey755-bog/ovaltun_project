from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('catalog/', views.catalog, name='catalog'),
    path('product/<slug:slug>/', views.product_detail, name='product'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:item_id>/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('admin-orders/', views.admin_orders, name='admin_orders'),
    path('admin-order/<int:order_id>/edit/', views.admin_order_edit, name='admin_order_edit'),
    path('admin-order/<int:order_id>/delete/', views.admin_order_delete, name='admin_order_delete'),
    path('promotions/', views.promotions, name='promotions'),
    path('customers/', views.customers, name='customers'),
    path('delivery/', views.delivery, name='delivery'),
    path('news/', views.news, name='news'),
    path('contacts/', views.contacts, name='contacts'),
    path('admin-users/', views.admin_users, name='admin_users'),
    path('admin-user/<int:user_id>/', views.admin_user_detail, name='admin_user_detail'),
]