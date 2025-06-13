from django.shortcuts import render
from django.views.generic import View
from .models import Coffee


class HomeView(View):
    def get(self, request):
        coffee = Coffee.objects.all()
        context = {
            'coffee':coffee
        }
        return render(request, 'index.html',context)
    
class AboutView(View):
    def get(self, request):
        return render(request, 'about.html')
    
class ContactView(View):
    def get(self, request):
        return render(request, 'contact.html')
    
class ServiceView(View):
    def get(request):
        return render(request, 'service.html')
    
class MenuView(View):
    def get(self, request):
        return render(request, 'menu.html')
    
class ReservationView(View):
    def get(self, request):
        return render(request, 'reservation.html')
    
class TestimonialView(View):
    def get(self, request):
        return render(request, 'testimonial.html')
    

    



    



