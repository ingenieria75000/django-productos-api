from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('comprar/<int:producto_id>/', views.comprar, name='comprar'),
]
