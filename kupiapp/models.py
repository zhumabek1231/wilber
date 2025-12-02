from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator,MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProFile(AbstractUser):
    age = models.PositiveIntegerField( validators=[MinValueValidator(15),MaxValueValidator(60)],null=True, blank=True)
    phone_namber = PhoneNumberField()
    STATUS_CHOICES = (
        ('gold', 'gold'),
        ('silver','silver'),
        ('bronze','bronze'),
        ('simple','simple')
    )
    status = models.CharField(max_length= 16,choices= STATUS_CHOICES,default='simple')
    date_registered = models.DateField(auto_now_add=True)
    def __str__(self):
        return f'{self.first_name},{self.last_name}'


class Category(models.Model):
    category_image = models.ImageField(upload_to= 'category_images')
    category_name = models.CharField(max_length=20,unique=True)
    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category=models.ForeignKey(Category, on_delete= models.CASCADE,related_name= 'subcategory_list')
    sub_category_name = models.CharField (max_length=50)


    def __str__(self):
        return self.sub_category_name

class Product(models.Model):
    subcategory = models.ForeignKey(SubCategory,on_delete=models.CASCADE,related_name= 'praducts')
    product_name = models.CharField(max_length= 50)
    price = models.PositiveIntegerField()
    article_namber = models.PositiveIntegerField(unique= True)
    discription = models.TextField()
    video = models.FileField(upload_to= 'product_videos',null=True ,blank= True)
    product_type = models.CharField(max_length=100, default='Unknown')
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.product_name
    def get_avg_rating(self):
        review =  self.product_reviews.all()
        if review.exists():
            return round(sum([i.stars for i in review ]) /review.count(),2)

        return 0

    def get_count_people(self):
        return self.product_reviews.count()



class ProductImage(models.Model):
    product =models.ForeignKey(Product,on_delete= models.CASCADE,related_name = 'product_photos')
    image = models.ImageField(upload_to= 'product_images')

    def __str__(self):
        return f'{self.product}, {self.image}'

class  Review(models.Model):
    user = models.ForeignKey(UserProFile, on_delete= models.CASCADE)
    product = models.ForeignKey(Product,on_delete= models.CASCADE,related_name='product_reviews')
    text = models.TextField()
    stars = models.PositiveIntegerField(choices= [(i,str(i)) for i in range(1,6)])
    created_date = models.DateField(auto_now_add= True)

    def __str__(self):
        return f'{self.user}, {self.product}'


class Cart(models.Model):
    user =models.OneToOneField(UserProFile, on_delete= models.CASCADE)
    def get_total_price(self):
        return sum([i.get_total_price() for i in self.items.all()])

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete= models.CASCADE, related_name= "items")
    product = models.ForeignKey (Product ,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField (default= 1)

    def get_total_price(self):
        return self.quantity * self.product.price




