from django.dispatch import receiver
from django.db.models.signals import pre_save
from .models import MenuItem,Menu

@receiver(pre_save,sender=MenuItem)
def set_url_hendler(sender,instance:MenuItem,**kwargs):
    if instance.parent and instance.menu != instance.parent.menu:
        instance.menu = instance.parent.menu
    
    item_url_title = instance.title.replace("/","").replace(" ","_")
    if instance.parent:
        instance.url = f"{instance.parent.url}{item_url_title}/"
        return 
    instance.url = f"{instance.menu.url}{item_url_title}/" 
    return

@receiver(pre_save,sender=Menu)
def url_corrected_gen(sender,instance:Menu,**kwargs):
    new_url = instance.url.replace("/","").replace(" ","_")
    instance.url = f"{new_url}/"
    return