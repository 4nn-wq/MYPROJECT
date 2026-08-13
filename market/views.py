from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages

from .models import (
    FARMERPROFILE,
    BUYERPROFILE,
    PRODUCT,
    ORDER,
    CART,
    CARTITEM,
    PAYMENT,
    REVIEW,
)

from .forms import (
    ProductForm,
    ReviewForm,
    RegisterForm,
)



# =========================
# REGISTER
# =========================

def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            role = form.cleaned_data["role"]


            if role == "farmer":

                FARMERPROFILE.objects.create(
                    user=user
                )

            else:

                BUYERPROFILE.objects.create(
                    user=user
                )


            login(request, user)

            messages.success(
                request,
                "Account created successfully!"
            )

            return redirect("home")


    else:

        form = RegisterForm()


    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )




# =========================
# HOME
# =========================

def home(request):

    products = PRODUCT.objects.filter(
        available=True
    ).order_by("-created_at")


    return render(
        request,
        "home.html",
        {
            "products": products
        }
    )





# =========================
# FARMER DASHBOARD
# =========================

@login_required
def farmer_dashboard(request):

    farmer = get_object_or_404(
        FARMERPROFILE,
        user=request.user
    )


    products = PRODUCT.objects.filter(
        farmer=farmer
    ).order_by("-created_at")


    orders = ORDER.objects.filter(
        product__farmer=farmer
    )


    return render(
        request,
        "farmer_dashboard.html",
        {
            "products": products,
            "orders": orders,
            "order_count": orders.count(),
        }
    )





# =========================
# ADD PRODUCT
# =========================

@login_required
def add_product(request):

    farmer = get_object_or_404(
        FARMERPROFILE,
        user=request.user
    )


    if request.method == "POST":

        form = ProductForm(
            request.POST,
            request.FILES
        )


        if form.is_valid():

            product = form.save(
                commit=False
            )

            product.farmer = farmer

            product.save()


            messages.success(
                request,
                "Product added successfully!"
            )


            return redirect(
                "farmer_dashboard"
            )


    else:

        form = ProductForm()



    return render(
        request,
        "add_product.html",
        {
            "form": form
        }
    )





# =========================
# PRODUCT DETAILS
# =========================

def product_details(request, id):

    product = get_object_or_404(
        PRODUCT,
        id=id
    )


    reviews = REVIEW.objects.filter(
        product=product
    ).order_by("-created_at")


    return render(request, "product_details.html", {
    "product": product
    
    })




# =========================
# DELETE PRODUCT
# =========================

@login_required
def delete_product(request, id):

    farmer = get_object_or_404(
        FARMERPROFILE,
        user=request.user
    )


    product = get_object_or_404(
        PRODUCT,
        id=id,
        farmer=farmer
    )


    product.delete()


    messages.success(
        request,
        "Product deleted successfully!"
    )


    return redirect(
        "farmer_dashboard"
    )





# =========================
# ADD TO CART
# =========================

@login_required
def add_to_cart(request, id):

    buyer = get_object_or_404(
        BUYERPROFILE,
        user=request.user
    )


    product = get_object_or_404(
        PRODUCT,
        id=id
    )


    cart, created = CART.objects.get_or_create(
        buyer=buyer
    )


    quantity = int(
        request.POST.get(
            "quantity",
            1
        )
    )


    if quantity < 1:

        quantity = 1



    item, created = CARTITEM.objects.get_or_create(
        cart=cart,
        product=product
    )


    if created:

        item.quantity = quantity

    else:

        item.quantity += quantity


    item.save()


    messages.success(
        request,
        "Product added to cart!"
    )


    return redirect(
        "cart"
    )





# =========================
# CART
# =========================

@login_required
def cart(request):

    buyer = get_object_or_404(
        BUYERPROFILE,
        user=request.user
    )


    cart, created = CART.objects.get_or_create(
        buyer=buyer
    )


    items = CARTITEM.objects.filter(
        cart=cart
    )


    return render(
        request,
        "cart.html",
        {
            "items": items,
            "cart": cart
        }
    )





# =========================
# CHECKOUT
# =========================

@login_required
def checkout(request):

    buyer = get_object_or_404(
        BUYERPROFILE,
        user=request.user
    )


    cart = get_object_or_404(
        CART,
        buyer=buyer
    )


    items = CARTITEM.objects.filter(
        cart=cart
    )


    if not items.exists():

        messages.warning(
            request,
            "Your cart is empty!"
        )

        return redirect(
            "cart"
        )



    for item in items:


        if item.quantity > item.product.quantity:

            messages.error(
                request,
                f"Not enough stock for {item.product.name}"
            )

            return redirect(
                "cart"
            )



        ORDER.objects.create(

            buyer=buyer,

            product=item.product,

            quantity=item.quantity,

            total_price=item.product.price * item.quantity

        )



        item.product.quantity -= item.quantity



        if item.product.quantity == 0:

            item.product.available = False



        item.product.save()



    items.delete()



    messages.success(
        request,
        "Order placed successfully!"
    )


    return redirect(
        "orders"
    )





# =========================
# BUYER ORDERS
# =========================

@login_required
def orders(request):

    buyer = get_object_or_404(
        BUYERPROFILE,
        user=request.user
    )


    orders = ORDER.objects.filter(
        buyer=buyer
    ).order_by("-created_at")


    return render(
        request,
        "orders.html",
        {
            "orders": orders
        }
    )





# =========================
# FARMER ORDERS
# =========================

@login_required
def farmer_orders(request):

    farmer = get_object_or_404(
        FARMERPROFILE,
        user=request.user
    )


    orders = ORDER.objects.filter(
        product__farmer=farmer
    ).order_by("-created_at")


    return render(
        request,
        "farmer_orders.html",
        {
            "orders": orders
        }
    )





# =========================
# UPDATE ORDER
# =========================

@login_required
def update_order(request, id):

    farmer = get_object_or_404(
        FARMERPROFILE,
        user=request.user
    )


    order = get_object_or_404(
        ORDER,
        id=id,
        product__farmer=farmer
    )


    if request.method == "POST":

        order.status = request.POST.get(
            "status"
        )

        order.save()


        messages.success(
            request,
            "Order updated successfully!"
        )


    return redirect(
        "farmer_orders"
    )





# =========================
# PAYMENT
# =========================

@login_required
def payment(request, id):

    buyer = get_object_or_404(
        BUYERPROFILE,
        user=request.user
    )


    order = get_object_or_404(
        ORDER,
        id=id,
        buyer=buyer
    )


    if PAYMENT.objects.filter(
        order=order
    ).exists():

        messages.info(
            request,
            "Payment already completed."
        )

        return redirect(
            "orders"
        )



    if request.method == "POST":

        PAYMENT.objects.create(

            order=order,

            amount=order.total_price,

            method=request.POST.get(
                "method"
            ),

            transaction_id=request.POST.get(
                "transaction_id"
            ),

            status="Paid"

        )


        messages.success(
            request,
            "Payment successful!"
        )


        return redirect(
            "orders"
        )



    return render(
        request,
        "payment.html",
        {
            "order": order
        }
    )





# =========================
# REVIEW
# =========================

@login_required
def add_review(request, id):

    product = get_object_or_404(
        PRODUCT,
        id=id
    )


    buyer = get_object_or_404(
        BUYERPROFILE,
        user=request.user
    )



    if request.method == "POST":

        form = ReviewForm(
            request.POST
        )


        if form.is_valid():

            review = form.save(
                commit=False
            )


            review.product = product

            review.buyer = buyer

            review.save()



            messages.success(
                request,
                "Review added!"
            )


            return redirect(
                "product_details",
                id=id
            )



    else:

        form = ReviewForm()



    return render(
        request,
        "review.html",
        {
            "form": form
        }
    )