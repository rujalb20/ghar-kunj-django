from django.contrib import admin
from .models import Property, PropertyImage, Amenity, VisitRequest, SiteSettings, ContactMessage


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1
    fields = ('image', 'alt_text')
@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'city', 'locality', 'listing_type', 'price', 'status')
    list_filter = ('listing_type', 'status', 'city')
    search_fields = ('title', 'city', 'locality')
    inlines = [PropertyImageInline]
@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')
    search_fields =('name',)

@admin.register(VisitRequest)
class VisitRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'property', 'phone', 'email', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields =('name', 'email', 'phone')
    list_editable = ('status',)
    readonly_fields = ('created_at',)

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    readonly_fields = ('created_at',)