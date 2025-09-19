from django.contrib import admin
from .models import Person, Team, Comment, Service, Useful

# Register your models here.

admin.site.register(Person)
admin.site.register(Team)
admin.site.register(Comment)
admin.site.register(Service)
admin.site.register(Useful)