from django.contrib import admin
from .models import Category, ModelProduct

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name','slug')

@admin.register(ModelProduct)
class ModelProductAdmin(admin.ModelAdmin):
    list_display = ('id','name','sku','category','price','is_active')
    list_filter = ('is_active','category')
    search_fields = ('name','sku')
