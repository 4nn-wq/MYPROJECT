from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from market import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [

    
    path("admin/", admin.site.urls),

    
    path("", views.home, name="home"),

    
    path("register/", views.register, name="register"),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="login.html"     
        ),
        name="login",
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(
            next_page="home"
        ),
        name="logout",
    ),

    
    path(
        "product/<int:id>/",
        views.product_details,
        name="product_details"
    ),

    path(
        "add-product/",
        views.add_product,
        name="add_product"
    ),

    path(
        "delete-product/<int:id>/",
        views.delete_product,
        name="delete_product"
    ),

    
    path(
        "cart/",
        views.cart,
        name="cart"
    ),

    path(
        "add-cart/<int:id>/",
        views.add_to_cart,
        name="add_to_cart"
    ),

    path(
        "checkout/",
        views.checkout,
        name="checkout"
    ),

    path(
        "orders/",
        views.orders,
        name="orders"
    ),

    path(
        "payment/<int:id>/",
        views.payment,
        name="payment"
    ),

    path(
        "review/<int:id>/",
        views.add_review,
        name="add_review"
    ),

    
    path(
        "farmer/",
        views.farmer_dashboard,
        name="farmer_dashboard"
    ),

    path(
        "farmer-orders/",
        views.farmer_orders,
        name="farmer_orders"
    ),

    path(
        "update-order/<int:id>/",
        views.update_order,
        name="update_order"
    ),

]

static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)