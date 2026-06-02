from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Product, Cart, CartItem, Order, OrderItem, UserProfile
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from .bad_words import contains_bad_words, censor_bad_words

@staff_member_required
def admin_users(request):
    """Страница со списком всех пользователей"""
    users = User.objects.all().order_by('-date_joined')
    
    total_users = users.count()
    total_orders = Order.objects.count()
    
    return render(request, 'mainapp/admin_users.html', {
        'users': users,
        'total_users': total_users,
        'total_orders': total_orders
    })

@staff_member_required
def admin_user_detail(request, user_id):
    """Страница просмотра профиля пользователя"""
    user = get_object_or_404(User, id=user_id)
    
    if not hasattr(user, 'profile'):
        UserProfile.objects.create(user=user)
    
    orders = Order.objects.filter(user=user).order_by('-created_at')
    
    return render(request, 'mainapp/admin_user_detail.html', {
        'user': user,
        'orders': orders
    })

def promotions(request):
    return render(request, 'mainapp/promotions.html')

def customers(request):
    return render(request, 'mainapp/customers.html')

def delivery(request):
    return render(request, 'mainapp/delivery.html')

def news(request):
    return render(request, 'mainapp/news.html')

def contacts(request):
    return render(request, 'mainapp/contacts.html')

@staff_member_required
def admin_orders(request):
    """Страница управления заказами"""
    orders = Order.objects.all().order_by('-created_at')
    
    # Статистика по статусам
    status_stats = {
        'new': orders.filter(status='new').count(),
        'processing': orders.filter(status='processing').count(),
        'paid': orders.filter(status='paid').count(),
        'delivered': orders.filter(status='delivered').count(),
        'completed': orders.filter(status='completed').count(),
        'cancelled': orders.filter(status='cancelled').count(),
    }
    
    return render(request, 'mainapp/admin_orders.html', {
        'orders': orders,
        'status_stats': status_stats
    })

@staff_member_required
def admin_order_edit(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        order.name = request.POST.get('name')
        order.phone = request.POST.get('phone')
        order.email = request.POST.get('email')
        order.address = request.POST.get('address')
        comment = request.POST.get('comment', '')
        
        if contains_bad_words(comment):
            messages.error(request, 'Комментарий содержит недопустимые слова. Пожалуйста, удалите их.')
            return render(request, 'mainapp/admin_order_edit.html', {'order': order})
        
        order.comment = censor_bad_words(comment)
        order.status = request.POST.get('status')
        
        total_price = request.POST.get('total_price')
        if total_price:
            order.total_price = total_price
        else:
            total = 0
            for item in order.items.all():
                total += item.price * item.quantity
            order.total_price = total
        
        order.save()
        
        messages.success(request, f'Заказ #{order.id} успешно обновлён!')
        return redirect('admin_orders')
    
    return render(request, 'mainapp/admin_order_edit.html', {'order': order})
@staff_member_required
def admin_order_delete(request, order_id):
    """Удаление заказа"""
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        order.delete()
        messages.success(request, f'Заказ #{order.id} удалён!')
        return redirect('admin_orders')
    
    return render(request, 'mainapp/admin_order_delete.html', {'order': order})

def index(request):
    categories = Category.objects.filter(is_active=True)[:6]
    hit_products = Product.objects.filter(in_stock=True, is_hit=True)[:10]
    return render(request, 'mainapp/index.html', {
        'categories': categories,
        'hit_products': hit_products
    })

@login_required
def profile_edit(request):
    if not hasattr(request.user, 'profile'):
        UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            request.user.email = email
            request.user.save()
        
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        
        profile = request.user.profile
        profile.phone = phone
        profile.address = address
        
        delete_avatar = request.POST.get('delete_avatar', False)
        
        if delete_avatar == 'on':
            if profile.avatar:
                profile.avatar.delete(save=False)
                profile.avatar = None
        elif request.FILES.get('avatar'):
            if profile.avatar:
                profile.avatar.delete(save=False)
            profile.avatar = request.FILES['avatar']
        
        profile.save()
        
        new_password = request.POST.get('new_password')
        new_password2 = request.POST.get('new_password2')
        
        if new_password:
            if new_password == new_password2:
                request.user.set_password(new_password)
                request.user.save()
                messages.success(request, 'Пароль успешно изменён! Пожалуйста, войдите снова.')
                return redirect('login')
            else:
                messages.error(request, 'Пароли не совпадают')
                return redirect('profile_edit')
        
        messages.success(request, 'Профиль успешно обновлён!')
        return redirect('profile')
    
    return render(request, 'mainapp/profile_edit.html')

def catalog(request):
    products = Product.objects.filter(in_stock=True)  # Только те, что в наличии
    return render(request, 'mainapp/catalog.html', {'products': products})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, in_stock=True)
    return render(request, 'mainapp/product.html', {'product': product})

def get_cart(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart

def cart_view(request):
    cart = get_cart(request)
    return render(request, 'mainapp/cart.html', {'cart': cart})

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, in_stock=True)
    cart = get_cart(request)
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart, product=product,
        defaults={'price': product.price_retail}
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, f'Товар "{product.name}" добавлен в корзину')
    return redirect('cart')

def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    messages.success(request, 'Товар удалён из корзины')
    return redirect('cart')

def update_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            cart_item.delete()
    return redirect('cart')

@login_required
def checkout(request):
    cart = get_cart(request)
    if cart.total_items() == 0:
        messages.warning(request, 'Корзина пуста')
        return redirect('cart')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        comment = request.POST.get('comment', '')
        
        if contains_bad_words(comment):
            messages.error(request, 'Комментарий содержит недопустимые слова. Пожалуйста, удалите их.')
            initial_data = {
                'name': name,
                'email': email,
                'phone': phone,
                'address': address,
                'comment': comment,
            }
            return render(request, 'mainapp/checkout.html', {'cart': cart, 'initial_data': initial_data})
        
        comment = censor_bad_words(comment)
        
        order = Order.objects.create(
            user=request.user,
            name=name,
            phone=phone,
            email=email,
            address=address,
            comment=comment,
            total_price=cart.total_price()
        )
        
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product_name=item.product.name,
                product_article=item.product.article,
                quantity=item.quantity,
                price=item.price
            )
        
        cart.items.all().delete()
        messages.success(request, f'Заказ #{order.id} успешно оформлен!')
        return redirect('profile')
    
    initial_data = {
        'name': request.user.get_full_name() or request.user.username,
        'email': request.user.email,
        'phone': request.user.profile.phone if hasattr(request.user, 'profile') and request.user.profile.phone else '',
        'address': request.user.profile.address if hasattr(request.user, 'profile') and request.user.profile.address else '',
    }
    
    return render(request, 'mainapp/checkout.html', {'cart': cart, 'initial_data': initial_data})
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        
        if password != password2:
            messages.error(request, 'Пароли не совпадают')
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Имя пользователя занято')
            return redirect('register')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email уже используется')
            return redirect('register')
        
        user = User.objects.create_user(username=username, email=email, password=password)
        
        profile, created = UserProfile.objects.get_or_create(
            user=user,
            defaults={'phone': phone, 'address': address}
        )
        
        if not created:
            if phone:
                profile.phone = phone
            if address:
                profile.address = address
            profile.save()
        
        login(request, user)
        messages.success(request, f'Добро пожаловать, {username}!')
        return redirect('index')
    
    return render(request, 'mainapp/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'С возвращением, {user.username}!')
            return redirect(request.GET.get('next', 'index'))
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
    return render(request, 'mainapp/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Вы вышли из аккаунта')
    return redirect('index')

@login_required
def profile(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'mainapp/profile.html', {'orders': orders})