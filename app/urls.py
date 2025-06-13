from django.urls import path
from .views import HomeView,AboutView,ContactView,ServiceView,ReservationView,TestimonialView,MenuView
urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('service/', ServiceView.as_view(), name='service'),
    path('reservation/', ReservationView.as_view(), name='reservation'),
    path('testimonial/', TestimonialView.as_view(), name='testimonial'),
    path('menu/', MenuView.as_view(), name='menu'),
    
]