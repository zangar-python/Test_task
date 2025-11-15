from django.test import TestCase
from .models import Menu, MenuItem

class MenuModelsTest(TestCase):
    def setUp(self):
        self.menu = Menu.objects.create(
            title="Main Menu",
            url="main/",
            named_url="main-menu"
        )
        self.item_root = MenuItem.objects.create(
            menu=self.menu,
            title="Home",
            url="main/home/"
        )
        self.item_child = MenuItem.objects.create(
            menu=self.menu,
            parent=self.item_root,
            title="SubHome",
            url="main/home/subhome/"
        )

    def test_menu_creation(self):
        self.assertEqual(Menu.objects.count(), 1)
        self.assertEqual(self.menu.title, "Main Menu")
        self.assertEqual(self.menu.url, "main/")
    
    def test_menu_item_creation(self):
        self.assertEqual(MenuItem.objects.count(), 2)
        self.assertEqual(self.item_root.title, "Home")
        self.assertEqual(self.item_child.parent, self.item_root)
        self.assertEqual(self.item_child.menu, self.menu)
    
    def test_str_methods(self):
        self.assertEqual(str(self.menu), f"{self.menu.pk}.{self.menu.title}")
        self.assertEqual(str(self.item_root), f"{self.item_root.pk}.{self.item_root.title}")
    
    def test_children_relation(self):
        children = self.item_root.childs.all() 
        self.assertIn(self.item_child, children)
        self.assertEqual(children.count(), 1)
