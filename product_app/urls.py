from django.urls import path
from . import views
urlpatterns = [
    path('',views.index),
    path('reg',views.reg),
    path('log',views.log),
    path('proadd',views.proadd),
    path('prosearch',views.prosearch),
    ]