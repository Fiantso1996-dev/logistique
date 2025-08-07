# logistics_app/admin.py

from django.contrib import admin
from .models import (
    Product, ProductCategory, Customer, Supplier,
    Warehouse, Inventory, Order, OrderItem, Shipment, Movement
)

# Enregistrement de ProductCategory
@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at', 'updated_at')
    search_fields = ('name',)

# Mise à jour de ProductAdmin pour inclure la catégorie
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'sku', 'weight', 'volume', 'created_at', 'updated_at')
    list_filter = ('category',)
    search_fields = ('name', 'sku', 'description')
    ordering = ('name',)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone_number', 'address', 'created_at')
    search_fields = ('name', 'email', 'phone_number', 'address')
    ordering = ('name',)

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_person', 'email', 'phone_number', 'created_at')
    search_fields = ('name', 'email', 'contact_person')
    ordering = ('name',)

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'total_capacity', 'used_space', 'percentage_occupied', 'created_at')
    search_fields = ('name', 'address')
    ordering = ('name',)
    readonly_fields = ('used_space', 'percentage_occupied')

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ('product', 'warehouse', 'quantity', 'last_updated')
    list_filter = ('warehouse', 'product')
    search_fields = ('product__name', 'warehouse__name')
    raw_id_fields = ('product', 'warehouse')

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    raw_id_fields = ('product',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer', 'order_date', 'status', 'total_amount', 'created_at')
    list_filter = ('status', 'order_date', 'customer')
    search_fields = ('order_number', 'customer__name', 'delivery_address')
    inlines = [OrderItemInline]
    date_hierarchy = 'order_date'
    raw_id_fields = ('customer',)

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('shipment_number', 'order', 'status', 'carrier', 'tracking_number', 'shipment_date', 'delivery_date_estimated', 'delivery_date_actual')
    list_filter = ('status', 'carrier', 'shipment_date')
    search_fields = ('shipment_number', 'tracking_number', 'destination_address', 'order__order_number')
    date_hierarchy = 'shipment_date'
    raw_id_fields = ('order',)

@admin.register(Movement)
class MovementAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'movement_type', 'from_location', 'to_location', 'movement_date', 'order', 'shipment', 'created_by')
    list_filter = ('movement_type', 'from_location', 'to_location', 'movement_date')
    search_fields = ('product__name', 'notes', 'order__order_number', 'shipment__shipment_number')
    date_hierarchy = 'movement_date'
    raw_id_fields = ('product', 'from_location', 'to_location', 'order', 'shipment', 'created_by')
    readonly_fields = ('created_by',)