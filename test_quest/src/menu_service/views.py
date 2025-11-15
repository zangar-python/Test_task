from django.shortcuts import render
from .models import Menu
# Create your views here.

def main_menu_views(request,url):
    return render(request,"main.html",{"active_path":url})
def menu_list(request):
    menu_list = Menu.objects.prefetch_related("items")
    return render(request,"list_menu.html",{"menu_list":menu_list})