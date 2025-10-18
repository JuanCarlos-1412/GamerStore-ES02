
# (Optional) In case you want app-level urls later.
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='home'),
]
