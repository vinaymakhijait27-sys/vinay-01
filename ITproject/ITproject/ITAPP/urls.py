from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    
    path('dashboard/', views.dashboard, name='dashboard'),
    path('product_list/', views.product_list, name='product_list'),  # Root URL: http://127.0.0.1:8000/
    
    # You can add more paths like dashboard etc. later
    path('home/',views.home_page,name='home_page'),
    path('logout/',views.logout_view,name='logout'),
    path('add_product/',views.add_product,name='add_product'),
    path("edit/<str:registration_number>/", views.edit_product, name="edit_product"),
    path('delete/<str:registration_number>/', views.delete_product, name='delete_product'),
    
]