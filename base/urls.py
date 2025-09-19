from django.contrib import admin
from django.urls import path
from .views import Home, TEAM, Contact, FAQ, Service_detail, Services, Sign_in, sign_up, Terms_conditions, Testimonials

urlpatterns = [
    path('', Home, name = 'home_page'),
    path('team/', TEAM, name = "team_page"),
    path('Contact/', Contact, name = 'Contact_page'),
    path('FAQ/', FAQ, name = 'FAQ_page'),
    path('Service_detail/', Service_detail, name = 'Service_detail_page'),
    path('Services/', Services, name = 'Services_page'),
    path('Sign_in/', Sign_in, name = 'Sign_in_page'),
    path('sign_up/', sign_up, name = 'sign_up_page'),
    path('Terms_conditions/', Terms_conditions, name = 'Terms_conditions_page'),
    path('Testimonials/', Testimonials, name = 'Testimonials_page'),
]
