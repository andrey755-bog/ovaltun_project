from django.contrib import admin
from .models import Category, Product, Order, OrderItem
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'address')

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product_name', 'product_article', 'quantity', 'price')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'article', 'price_retail', 'in_stock', 'is_hit')
    list_filter = ('category', 'in_stock')
    search_fields = ('name', 'article')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'phone', 'email')
    readonly_fields = ('created_at',)
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Информация о клиенте', {
            'fields': ('name', 'phone', 'email', 'address')
        }),
        ('Информация о заказе', {
            'fields': ('status', 'total_price', 'comment')
        }),
        ('Системное', {
            'fields': ('user', 'created_at')
        }),
    )