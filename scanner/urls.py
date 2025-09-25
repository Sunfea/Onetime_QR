from django.urls import path
from scanner import views


urlpatterns = [
    path('generator',views.genView, name='generator' ),
    path('scanner', views.scannerView, name='scanner')
]
