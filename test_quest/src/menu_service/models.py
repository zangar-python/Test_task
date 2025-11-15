from django.db import models

class Menu(models.Model):
    title = models.CharField(max_length=155,unique=True)
    url = models.CharField(max_length=355,null=False,blank=False,unique=True)
    named_url = models.CharField(max_length=355,null=True,blank=True)
    def __str__(self):
        return f"{self.pk}.{self.title}"

class MenuItem(models.Model):
    menu = models.ForeignKey(Menu,on_delete=models.CASCADE,related_name="items")
    parent = models.ForeignKey("self",on_delete=models.CASCADE,related_name="childs",blank=True,null=True)
    title = models.CharField(max_length=155,unique=True)
    url = models.CharField(max_length=355,blank=True,unique=True)
    def __str__(self):
        return f"{self.pk}.{self.title}"