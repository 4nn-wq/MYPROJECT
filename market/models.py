from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
# Create your models here.
COUNTY_CHOICES = [
    ("Baringo", "Baringo"),
    ("Bomet", "Bomet"),
    ("Bungoma", "Bungoma"),
    ("Busia", "Busia"),
    ("Elgeyo-Marakwet", "Elgeyo-Marakwet"),
    ("Embu", "Embu"),
    ("Garissa", "Garissa"),
    ("Homa Bay", "Homa Bay"),
    ("Isiolo", "Isiolo"),
    ("Kajiado", "Kajiado"),
    ("Kakamega", "Kakamega"),
    ("Kericho", "Kericho"),
    ("Kiambu", "Kiambu"),
    ("Kilifi", "Kilifi"),
    ("Kirinyaga", "Kirinyaga"),
    ("Kisii", "Kisii"),
    ("Kisumu", "Kisumu"),
    ("Kitui", "Kitui"),
    ("Kwale", "Kwale"),
    ("Laikipia", "Laikipia"),
    ("Lamu", "Lamu"),
    ("Machakos", "Machakos"),
    ("Makueni", "Makueni"),
    ("Mandera", "Mandera"),
    ("Marsabit", "Marsabit"),
    ("Meru", "Meru"),
    ("Migori", "Migori"),
    ("Mombasa", "Mombasa"),
    ("Murang'a", "Murang'a"),
    ("Nairobi", "Nairobi"),
    ("Nakuru", "Nakuru"),
    ("Nandi", "Nandi"),
    ("Narok", "Narok"),
    ("Nyamira", "Nyamira"),
    ("Nyandarua", "Nyandarua"),
    ("Nyeri", "Nyeri"),
    ("Samburu", "Samburu"),
    ("Siaya", "Siaya"),
    ("Taita-Taveta", "Taita-Taveta"),
    ("Tana River", "Tana River"),
    ("Tharaka-Nithi", "Tharaka-Nithi"),
    ("Trans Nzoia", "Trans Nzoia"),
    ("Turkana", "Turkana"),
    ("Uasin Gishu", "Uasin Gishu"),
    ("Vihiga", "Vihiga"),
    ("Wajir", "Wajir"),
    ("West Pokot", "West Pokot"),
]

DELIVERY_CHOICES=[
    ("Pickup", " FarmerPickup"),
    ("Farmer Delivery", "FarmerDelivers")
] 

CATEGORY_CHOICES=[
    ("Maize", "Maize"),
    ("Beans", "Beans"),
    ("Rice", "Rice"),
    ("Wheat", "Wheat"),
    ("Potatoes", "Potatoes"),
    ("Tomatoes", "Tomatoes"),
    ("Onions", "Onions"),
    ("Cabbages", "Cabbages"),
    ("Kale (Sukuma Wiki)", "Kale (Sukuma Wiki)"),
    ("Avocado", "Avocado"),
    ("Bananas", "Bananas"),
    ("Mangoes", "Mangoes"),
    ("Milk", "Milk"),
    ("Eggs", "Eggs"),
    ("Chicken", "Chicken"),
    ("Beef", "Beef"),
    ("Goat Meat", "Goat Meat"),
    ("Fish", "Fish"),
    ("Honey", "Honey"),
]

UNIT_CHOICES=[
    ("Kg", "Kilogram (Kg)"),
    ("Gram", "Gram"),
    ("Ton", "Ton"),
    ("Bag", "Bag"),
    ("Sack", "Sack"),
    ("Crate", "Crate"),
    ("Basket", "Basket"),
    ("Bunch", "Bunch"),
    ("Piece", "Piece"),
    ("Dozen", "Dozen"),
    ("Tray", "Tray"),
    ("Litre", "Litre"),
    ("Millilitre", "Millilitre"),
    ("Packet", "Packet"),
    ("Bundle", "Bundle"),

]

class FARMERPROFILE(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    address = models.TextField(
        blank=True
    )


    def __str__(self):
        return self.user.username




class BUYERPROFILE(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    address = models.TextField(
        blank=True
    )


    def __str__(self):
        return self.user.username




class PRODUCT(models.Model):

    COUNTY_CHOICES = [
        ("Baringo", "Baringo"),
        ("Bomet", "Bomet"),
        ("Bungoma", "Bungoma"),
        ("Busia", "Busia"),
        ("Elgeyo-Marakwet", "Elgeyo-Marakwet"),
        ("Embu", "Embu"),
        ("Garissa", "Garissa"),
        ("Homa Bay", "Homa Bay"),
        ("Isiolo", "Isiolo"),
        ("Kajiado", "Kajiado"),
        ("Kakamega", "Kakamega"),
        ("Kericho", "Kericho"),
        ("Kiambu", "Kiambu"),
        ("Kilifi", "Kilifi"),
        ("Kirinyaga", "Kirinyaga"),
        ("Kisii", "Kisii"),
        ("Kisumu", "Kisumu"),
        ("Kitui", "Kitui"),
        ("Kwale", "Kwale"),
        ("Laikipia", "Laikipia"),
        ("Lamu", "Lamu"),
        ("Machakos", "Machakos"),
        ("Makueni", "Makueni"),
        ("Mandera", "Mandera"),
        ("Marsabit", "Marsabit"),
        ("Meru", "Meru"),
        ("Migori", "Migori"),
        ("Mombasa", "Mombasa"),
        ("Murang'a", "Murang'a"),
        ("Nairobi", "Nairobi"),
        ("Nakuru", "Nakuru"),
        ("Nandi", "Nandi"),
        ("Narok", "Narok"),
        ("Nyamira", "Nyamira"),
        ("Nyandarua", "Nyandarua"),
        ("Nyeri", "Nyeri"),
        ("Samburu", "Samburu"),
        ("Siaya", "Siaya"),
        ("Taita-Taveta", "Taita-Taveta"),
        ("Tana River", "Tana River"),
        ("Tharaka-Nithi", "Tharaka-Nithi"),
        ("Trans Nzoia", "Trans Nzoia"),
        ("Turkana", "Turkana"),
        ("Uasin Gishu", "Uasin Gishu"),
        ("Vihiga", "Vihiga"),
        ("Wajir", "Wajir"),
        ("West Pokot", "West Pokot"),
    ]

    DELIVERY_CHOICES = [
        ("Pickup", "Farmer Pickup"),
        ("Farmer Delivery", "Farmer Delivers"),
    ]

    CATEGORY_CHOICES = [
        ("Maize", "Maize"),
        ("Beans", "Beans"),
        ("Rice", "Rice"),
        ("Wheat", "Wheat"),
        ("Potatoes", "Potatoes"),
        ("Tomatoes", "Tomatoes"),
        ("Onions", "Onions"),
        ("Cabbages", "Cabbages"),
        ("Kale (Sukuma Wiki)", "Kale (Sukuma Wiki)"),
        ("Avocado", "Avocado"),
        ("Bananas", "Bananas"),
        ("Mangoes", "Mangoes"),
        ("Milk", "Milk"),
        ("Eggs", "Eggs"),
        ("Chicken", "Chicken"),
        ("Beef", "Beef"),
        ("Goat Meat", "Goat Meat"),
        ("Fish", "Fish"),
        ("Honey", "Honey"),
    ]

    UNIT_CHOICES = [
        ("Kg", "Kilogram (Kg)"),
        ("Gram", "Gram"),
        ("Ton", "Ton"),
        ("Bag", "Bag"),
        ("Sack", "Sack"),
        ("Crate", "Crate"),
        ("Basket", "Basket"),
        ("Bunch", "Bunch"),
        ("Piece", "Piece"),
        ("Dozen", "Dozen"),
        ("Tray", "Tray"),
        ("Litre", "Litre"),
        ("Millilitre", "Millilitre"),
        ("Packet", "Packet"),
        ("Bundle", "Bundle"),
    ]

    farmer = models.ForeignKey(
        FARMERPROFILE,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default="maize"
    )

    quantity = models.PositiveIntegerField(default=1)

    unit = models.CharField(
        max_length=50,
        choices=UNIT_CHOICES,
        default="kg"
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    county = models.CharField(
        max_length=50,
        choices=COUNTY_CHOICES,
        default="Nairobi"
    )

    delivery_option = models.CharField(
        max_length=20,
        choices=DELIVERY_CHOICES,
        default="pickup"
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True
    )

    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name




class CART(models.Model):

    buyer = models.OneToOneField(
        BUYERPROFILE,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.buyer.user.username
    @property
    def total(self):
      return sum(
        item.subtotal
        for item in self.cartitem_set.all()
    )



class CARTITEM(models.Model):

    cart = models.ForeignKey(
        CART,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        PRODUCT,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        default=1
    )


    @property
    def subtotal(self):

        return self.product.price * self.quantity



    def __str__(self):
        return self.product.name




class ORDER(models.Model):

    STATUS = (

        ("Pending","Pending"),

        ("Processing","Processing"),

        ("Shipped","Shipped"),

        ("Delivered","Delivered"),

        ("Paid","Paid"),

    )


    buyer = models.ForeignKey(
        BUYERPROFILE,
        on_delete=models.CASCADE
    )


    product = models.ForeignKey(
        PRODUCT,
        on_delete=models.CASCADE
    )


    quantity = models.PositiveIntegerField()


    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="Pending"
    )


    created_at = models.DateTimeField(
        default=timezone.now
    )



    def __str__(self):
        return f"Order {self.id}"





class PAYMENT(models.Model):

    order = models.OneToOneField(
        ORDER,
        on_delete=models.CASCADE
    )


    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


    method = models.CharField(
        max_length=50
    )


    transaction_id = models.CharField(
        max_length=100
    )


    status = models.CharField(
        max_length=20,
        default="Pending"
    )


    paid_at = models.DateTimeField(
        auto_now_add=True
    )



    def __str__(self):
        return self.transaction_id





class REVIEW(models.Model):

    product = models.ForeignKey(
        PRODUCT,
        on_delete=models.CASCADE
    )


    buyer = models.ForeignKey(
        BUYERPROFILE,
        on_delete=models.CASCADE
    )


    rating = models.PositiveIntegerField(
        default=5
    )


    comment = models.TextField()



    created_at = models.DateTimeField(
        auto_now_add=True
    )



    def __str__(self):
        return self.product.name

