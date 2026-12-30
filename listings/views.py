from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Property, PropertyImage, Amenity, SiteSettings, VisitRequest
from .forms import VisitRequestForm, ContactForm
from django.core.paginator import Paginator 

def home(request):
    site_settings = SiteSettings.objects.first()
    property_types = Property.objects.filter(status='available').values_list('property_type', flat=True).distinct()
    featured_properties = (Property.objects.filter(status='available'))[:6]
    context = {'site_settings':site_settings,
               'property_types':property_types,
               'featured_properties':featured_properties}
    return render(request, 'listings/home.html', context)
def property_list(request):
    properties = Property.objects.filter(status='available')
    selected_locality = request.GET.get("locality", "").strip()
    selected_bhk = request.GET.get("bhk", "").strip()
    selected_city = request.GET.get('city', '').strip()
    max_price = request.GET.get('max_price', '').strip()
    listing_type = request.GET.get('listing_type', '').strip()
    if selected_locality:
        properties = properties.filter(locality__iexact=selected_locality)
    if selected_bhk.isdigit():
        properties = properties.filter(bhk=int(selected_bhk))
    if selected_city:
        properties = properties.filter(city__iexact=selected_city)
    if max_price.isdigit():
        properties = properties.filter(price__lte=int(max_price))
    if listing_type:
        properties = properties.filter(listing_type=listing_type)
    paginator = Paginator(properties, 6)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = { 'properties': properties,
                'selected_locality': selected_locality,
                'selected_bhk': selected_bhk,
                'selected_city': selected_city,
                'max_price': max_price,
                'listing_type': listing_type,
                'page_obj': page_obj,
                }
    return render(request, 'listings/property_list.html', context) 
def property_detail(request, slug):
    property = get_object_or_404( Property, slug=slug, status='available')
    if request.method == 'POST':
        form = VisitRequestForm(request.POST)
        if form.is_valid():
            visit_request = form.save(commit=False)
            visit_request.property = property
            visit_request.save()
            messages.success( request, f"Thankyou ! Your visit request for {property.title} has been submitted.")
            return redirect('listings:property_detail', slug=property.slug)
    else:
        form = VisitRequestForm()
    context = { 'property': property,
                'form': form,}            
    return render(request, 'listings/property_detail.html', context)  
def about(request):
    site_settings = SiteSettings.objects.first()
    return render(request, 'listings/about.html', {'site_settings': site_settings})        
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank You ! Your message has been sent.")
            return redirect("listings:contact")
    else:
        form = ContactForm()
    return render (request, 'listings/contact.html', {"form": form})            
