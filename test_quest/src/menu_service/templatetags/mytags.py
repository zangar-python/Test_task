from django import template
from ..models import Menu
from django.http.request import HttpRequest
register = template.Library()

@register.inclusion_tag("menu/draw_menu.html", takes_context=True)
def draw_menu(context, menu_url_name):
    data_res = OptimizeDataRes(menu_url_name,context)
    return data_res.READY()

class OptimizeDataRes:
    def __init__(self,menu_url_name,context):
        self.url_name = menu_url_name
        self.request : HttpRequest = context['request']
        self.menu = None
        self.path = self.request.path.replace("/","",1)
        self.is_menu = False
        self.active_item = None
        pass
    def set_menu(self):
        if self.menu is not None:
            return self.menu
        menu = Menu.objects.prefetch_related("items").filter(named_url=self.url_name)
        if not menu.exists():
            return False
        self.menu = menu.first()
        return menu.first()
    def is_menu_active(self):
        if self.menu.url == self.path:
            self.is_menu = True
            return True
        return False
    def get_active_item(self):
        item = self.menu.items.filter(url=self.path)
        if not item.exists():
            return False
        self.active_item = item.first()
        return item.first
    def ERR(self,data):
        return {
            "err":data
        }
    def READY(self):
        menu = self.set_menu()
        if not menu:
            return self.ERR("Menu is not founded")
        if self.is_menu_active():
            return self.RESULT()
        item = self.get_active_item()
        if not item:
            return self.ERR(f"Is not active {self.menu}")
        return self.RESULT()
        
    def RESULT(self):
        return {
            "request":self.request,
            "menu":self.menu,
            "active_path":self.path,
            "is_menu":self.is_menu,
            "item":self.active_item
        }