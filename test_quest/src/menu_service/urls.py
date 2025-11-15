from django.urls import path
from .views import main_menu_views,menu_list

urlpatterns = [
    path("<path:url>/",main_menu_views,name="main-menu-views"),
    path("",menu_list,name="menu list")
]
