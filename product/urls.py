# logistics_app/urls.py

from django.urls import path
from . import views

app_name = 'logistics_app'

urlpatterns = [
    # Tableau de bord / Accueil
    path('', views.HomePageView.as_view(), name='home'),

    # URLs des Produits
    path('products/', views.ProductListView.as_view(), name='product_list'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('products/new/', views.ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/edit/', views.ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product_delete'),

    # Nouvelles URLs des Catégories de Produits
    path('productcategories/', views.ProductCategoryListView.as_view(), name='productcategory_list'),
    path('productcategories/new/', views.ProductCategoryCreateView.as_view(), name='productcategory_create'),
    path('productcategories/<int:pk>/edit/', views.ProductCategoryUpdateView.as_view(), name='productcategory_update'),
    path('productcategories/<int:pk>/delete/', views.ProductCategoryDeleteView.as_view(), name='productcategory_delete'),

    # URLs des Clients
    path('customers/', views.CustomerListView.as_view(), name='customer_list'),
    path('customers/<int:pk>/', views.CustomerDetailView.as_view(), name='customer_detail'),
    path('customers/new/', views.CustomerCreateView.as_view(), name='customer_create'),
    path('customers/<int:pk>/edit/', views.CustomerUpdateView.as_view(), name='customer_update'),
    path('customers/<int:pk>/delete/', views.CustomerDeleteView.as_view(), name='customer_delete'),

    # URLs des Fournisseurs
    path('suppliers/', views.SupplierListView.as_view(), name='supplier_list'),
    path('suppliers/<int:pk>/', views.SupplierDetailView.as_view(), name='supplier_detail'),
    path('suppliers/new/', views.SupplierCreateView.as_view(), name='supplier_create'),
    path('suppliers/<int:pk>/edit/', views.SupplierUpdateView.as_view(), name='supplier_update'),
    path('suppliers/<int:pk>/delete/', views.SupplierDeleteView.as_view(), name='supplier_delete'),

    # URLs des Entrepôts
    path('warehouses/', views.WarehouseListView.as_view(), name='warehouse_list'),
    path('warehouses/<int:pk>/', views.WarehouseDetailView.as_view(), name='warehouse_detail'),
    path('warehouses/new/', views.WarehouseCreateView.as_view(), name='warehouse_create'),
    path('warehouses/<int:pk>/edit/', views.WarehouseUpdateView.as_view(), name='warehouse_update'),
    path('warehouses/<int:pk>/delete/', views.WarehouseDeleteView.as_view(), name='warehouse_delete'),

    # URLs de l'Inventaire
    path('inventory/', views.InventoryListView.as_view(), name='inventory_list'),
    path('inventory/<int:pk>/', views.InventoryDetailView.as_view(), name='inventory_detail'),
    path('inventory/new/', views.InventoryCreateView.as_view(), name='inventory_create'),
    path('inventory/<int:pk>/edit/', views.InventoryUpdateView.as_view(), name='inventory_update'),
    path('inventory/<int:pk>/delete/', views.InventoryDeleteView.as_view(), name='inventory_delete'),

    # URLs des Commandes
    path('orders/', views.OrderListView.as_view(), name='order_list'),
    path('orders/<int:pk>/', views.OrderDetailView.as_view(), name='order_detail'),
    path('orders/new/', views.OrderCreateView.as_view(), name='order_create'),
    path('orders/<int:pk>/edit/', views.OrderUpdateView.as_view(), name='order_update'),
    path('orders/<int:pk>/delete/', views.OrderDeleteView.as_view(), name='order_delete'),

    # URLs des Expéditions
    path('shipments/', views.ShipmentListView.as_view(), name='shipment_list'),
    path('shipments/<int:pk>/', views.ShipmentDetailView.as_view(), name='shipment_detail'),
    path('shipments/new/', views.ShipmentCreateView.as_view(), name='shipment_create'),
    path('shipments/<int:pk>/edit/', views.ShipmentUpdateView.as_view(), name='shipment_update'),
    path('shipments/<int:pk>/delete/', views.ShipmentDeleteView.as_view(), name='shipment_delete'),

    # URLs des Mouvements de stock
    path('movements/', views.MovementListView.as_view(), name='movement_list'),
    path('movements/<int:pk>/', views.MovementDetailView.as_view(), name='movement_detail'),
    path('movements/new/', views.MovementCreateView.as_view(), name='movement_create'),
    path('movements/<int:pk>/edit/', views.MovementUpdateView.as_view(), name='movement_update'),
    path('movements/<int:pk>/delete/', views.MovementDeleteView.as_view(), name='movement_delete'),
]