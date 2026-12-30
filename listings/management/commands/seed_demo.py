from pathlib import Path
from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from listings.models import Property, PropertyImage, Amenity, SiteSettings

class Command(BaseCommand):
    help = "Seeds demo Properties, Property Images, Amenity, and site settings."
    DEMO_IMAGES = ["image1.webp", "image2.webp", "image3.webp", "image4.webp", "image5.webp", "image6.webp",]
    def attach_image(self, instance, field_name, filename):
        """Attaches a local file from media/ to an ImageField if not already set."""
        if getattr(instance, field_name):
            return
        image_path = Path(settings.MEDIA_ROOT) / filename
        if not image_path.exists():
            self.stdout.write(
                self.style.WARNING(f"Missing demo image: {image_path}")
            )
            return
        with image_path.open("rb") as img_file:
            getattr(instance, field_name).save(
                filename,
                File(img_file),
                save=True,
            )
    def handle(self, *args, **options):
        # 1. Site Settings (Singleton)
        SiteSettings.objects.update_or_create(
            pk=1,
            defaults={
                "agency_name": "Ghar Kunj",
                "email": "hello@gharkunj.com",
                "phone": "+91 98765 43210",
                "address": "Office 204, Sai Plaza, Sector 15, Navi Mumbai, Maharashtra 410206",
                "tagline": "Find a place to call home",
                "about_text": ("Ghar Kunj helps you find the right place to call home. Explore carefully selected residential properties for sale and rent, with guidance to make your property journey simple and convenient."
                ),
            },
        )

        # 2. Properties
        SAMPLE_PROPERTIES = [
            {
             "title": "Modern 2 BHK Apartment in Kharghar",
             "property_type": "Apartment",
             "listing_type": "sale",
             "city": "Navi Mumbai",
             "locality": "Kharghar",
             "bhk": 2,
             "price": 9500000.00,
             "area": 1150.00,
             "description": "Spacious 2 BHK flat near Central Park with modular kitchen, covered parking, and 24/7 security.",
             "image": "image1.webp",
             "amenities": ["Parking", "gym", "24/7 security", "Power backup"],
            },
            {
              "title": "Luxury 3 BHK villa in panvel",
             "property_type": "Villa",
             "listing_type": "sale",
             "city": "Navi Mumbai",
             "locality": "Panvel",
             "bhk": 3,
             "price": 18500000.00,
             "area": 2400.00,
             "description": "Independent 3 BHK villa with private garden, terrace sit-out, and easy access to Mumbai-Pune Expressway.",
             "image": "image2.webp",
             "amenities": ["Swimming pool", "garden", "Clubhouse", "Parking"],
            },
            {
              "title": "Furnished 1 BHK Flat in Vashi",
             "property_type": "Apartment",
             "listing_type": "rent",
             "city": "Navi Mumbai",
             "locality": "Vashi",
             "bhk": 1,
             "price": 28000.00,
             "area": 680.00, 
             "description": "Fully furnished 1 bhk apartment within walking distance of vashi railway station and malls.",             
             "image": "image3.webp",
             "amenities": ["Lift", "Power backup", "24/7 security"],
            },
            {
              "title": "Sea-view 3 BHK Apartment in Seawoods",
             "property_type": "Apartment",
             "listing_type": "sale",
             "city": "Navi Mumbai",
             "locality": "Seawoods",
             "bhk": 3,
             "price": 24000000.00,
             "area": 1650.00,
             "description": "High-floor 3 bhk apartment overlooking palm beach road with large balconies, modular kitchen, and two covered parking slots.",             
             "image": "image4.webp",
             "amenities": ["Swimming pool", "Clubhouse", "parking", "gym", "24/7 security"],
            },
            {
              "title": "Cozy 2 bhk flat in Nerul",
             "property_type": "Apartment",
             "listing_type": "rent",
             "city": "Navi Mumbai",
             "locality": "Nerul",
             "bhk": 2,
             "price": 36000.00,
             "area": 1020.00,
             "description": "Well-ventilated semi-furnished 2 bhk near DY Patil stadium and Nerul railway station, ideal for families.",
             "image": "image5.webp",
             "amenities": ["Lift", "Power backup", "Parking", "24/7 security"],
            },
            {
              "title": "Commercial office Space in CBD Belapur",
             "property_type": "Commercial",
             "listing_type": "rent",
             "city": "Navi Mumbai",
             "locality": "CBD Belapur",
             "bhk": None,
             "price": 65000.00,
             "area": 1400.00,
             "description": "Ready-to-move commercial office with 18 workstations, conference room, pantry, and walking access to belapur station",
             "image": "image6.webp",
             "amenities": ["Lift", "Power backup", "parking", "24/7 security"],
            },
        ]

        properties = {}
        for item in SAMPLE_PROPERTIES:
            prop, _ = Property.objects.update_or_create(
                slug=slugify(item["title"]),
                defaults={
                    "title": item["title"],
                    "description": item["description"],
                    "property_type": item["property_type"],
                    "listing_type": item["listing_type"],
                    "city": item["city"],
                    "locality": item["locality"],
                    "bhk": item["bhk"],
                    "price": item["price"],
                    "area": item["area"],
                },
            )
            properties[item["title"]] = prop
        
        for item in SAMPLE_PROPERTIES:
            prop = properties.get(item["title"])
            if not prop:
                continue
            if not prop.propertyimage_set.exists():
                prop_image = PropertyImage(property=prop, alt_text=f"Exterior and interior view of {item['title']} in {item['locality']}",)
                self.attach_image(prop_image, "image", item["image"])
                prop_image.save()
