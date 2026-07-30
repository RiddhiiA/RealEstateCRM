
from django.contrib import admin
from django.urls import path, include
from users import views as user_views
from properties import views as property_views


urlpatterns = [
    path('admin', admin.site.urls),
    path('',user_views.home),
    
    path('signup',user_views.signup_view,name='signup'),
    path('login',user_views.login_view,name='login'),
    path('logout',user_views.logout_view,name='logout'),
    
    path('admin-dashboard',user_views.admin_dashboard,name='admin_dashboard'),
    path('employee-dashboard',user_views.employee_dashboard,name='employee_dashboard'),
    path('customer-dashboard',user_views.customer_dashboard,name='customer_dashboard'),
    
    #property urls
    path('add-property',property_views.AddNewproperty_view,name='add-property'),
    path('properties/',property_views.property_list,name='property_list'),
    
    path('edit-property/<int:id>/',property_views.edit_property,name='edit_property'),
    path('delete-property/<int:id>/',property_views.delete_property,name='delete_property'),
    
    #any url that starts with wishlist/ will be handled by the wishlist app
    path('', include('wishlist.urls')),
]
