from django.db import models
from django.utils.text import slugify
# Create your models here.
class Property(models.Model):
    class ListingType(models.TextChoices):
        SALE = 'sale', 'For Sale'
        RENT = 'rent', 'For Rent'
    class PropertyStatus(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        SOLD = 'sold', 'Sold'
        RENTED = 'rented', 'Rented'    
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    property_type = models.CharField(max_length=50)
    listing_type = models.CharField(max_length=10, choices=ListingType.choices, default=ListingType.SALE,)
    city = models.CharField(max_length=100)
    locality = models.CharField(max_length=100)
    bhk = models.IntegerField(null=True, blank=True)
    price = models.DecimalField(max_digits=12 , decimal_places=2)
    area = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=PropertyStatus.choices, default=PropertyStatus.AVAILABLE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    amenities = models.ManyToManyField('Amenity', blank=True, related_name='properties')
    class Meta:
        verbose_name_plural = "Properties"
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or "property"
            slug = base_slug
            counter = 2
            while Property.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)
    def __str__(self):
        return self.title

class PropertyImage(models.Model):    
    property = models.ForeignKey(Property , on_delete=models.CASCADE)
    image = models.ImageField(upload_to='properties/')
    alt_text = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Image for {self.property.title}"

class Amenity(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True)
    class Meta:
        verbose_name_plural = "Amenities"
    def __str__(self):
        return self.name    

class VisitRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        CANCELLED = 'cancelled', 'Cancelled'
    property = models.ForeignKey(Property , on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    phone = models.CharField(max_length=15)
    preferred_date = models.DateField()
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} - {self.property.title}"


class SiteSettings(models.Model):
    agency_name = models.CharField(max_length=150)  
    tagline = models.CharField(max_length=200, blank=True)  
    logo = models.ImageField(upload_to='site/', blank=True)
    phone = models.CharField(max_length=15, blank=True)
    email = models.EmailField(max_length=254, blank=True)
    address = models.TextField(blank=True)
    about_text = models.TextField(blank=True)
    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"
    def __str__(self):
        return self.agency_name
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
    def __str__(self):
        return self.name    