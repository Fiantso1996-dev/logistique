# logistics_app/views.py

from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin # <-- Importation clé
from django.db.models import Q, Sum
from django.db import transaction

# Import de tous les modèles et formulaires
from .models import (
    Product, ProductCategory, Customer, Supplier,
    Warehouse, Inventory, Order, OrderItem, Shipment, Movement
)
from .forms import (
    ProductForm, CustomerForm, SupplierForm, WarehouseForm,
    InventoryForm, OrderForm, OrderItemFormSet, ShipmentForm, MovementForm
)


# --- Vues des Produits ---
class ProductListView(LoginRequiredMixin, ListView): # Protégée par LoginRequiredMixin
    model = Product
    template_name = 'logistics_app/product_list.html'
    context_object_name = 'products'
    paginate_by = 10
    ordering = ['name']

    def get_queryset(self):
        queryset = super().get_queryset().select_related('category')
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query) |
                Q(sku__icontains=query) |
                Q(category__name__icontains=query)
            )
        category_filter_id = self.request.GET.get('category')
        if category_filter_id:
            queryset = queryset.filter(category__id=category_filter_id)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ProductCategory.objects.all().order_by('name')
        return context

class ProductDetailView(LoginRequiredMixin, DetailView): # Protégée
    model = Product
    template_name = 'logistics_app/product_detail.html'
    context_object_name = 'product'

class ProductCreateView(LoginRequiredMixin, CreateView): # Protégée
    model = Product
    form_class = ProductForm
    template_name = 'logistics_app/product_form.html'
    success_url = reverse_lazy('logistics_app:product_list')

class ProductUpdateView(LoginRequiredMixin, UpdateView): # Protégée
    model = Product
    form_class = ProductForm
    template_name = 'logistics_app/product_form.html'
    success_url = reverse_lazy('logistics_app:product_list')

class ProductDeleteView(LoginRequiredMixin, DeleteView): # Protégée
    model = Product
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:product_list')

# --- Nouvelles Vues des Catégories de Produits ---
class ProductCategoryListView(LoginRequiredMixin, ListView): # Protégée
    model = ProductCategory
    template_name = 'logistics_app/productcategory_list.html'
    context_object_name = 'categories'
    paginate_by = 10
    ordering = ['name']

class ProductCategoryCreateView(LoginRequiredMixin, CreateView): # Protégée
    model = ProductCategory
    fields = ['name', 'description']
    template_name = 'logistics_app/productcategory_form.html'
    success_url = reverse_lazy('logistics_app:productcategory_list')

class ProductCategoryUpdateView(LoginRequiredMixin, UpdateView): # Protégée
    model = ProductCategory
    fields = ['name', 'description']
    template_name = 'logistics_app/productcategory_form.html'
    success_url = reverse_lazy('logistics_app:productcategory_list')

class ProductCategoryDeleteView(LoginRequiredMixin, DeleteView): # Protégée
    model = ProductCategory
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:productcategory_list')


# --- Autres Vues (toutes protégées) ---

class CustomerListView(LoginRequiredMixin, ListView):
    model = Customer
    template_name = 'logistics_app/customer_list.html'
    context_object_name = 'customers'
    paginate_by = 10
    ordering = ['name']

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(email__icontains=query) |
                Q(phone_number__icontains=query) |
                Q(address__icontains=query)
            )
        return queryset

class CustomerDetailView(LoginRequiredMixin, DetailView):
    model = Customer
    template_name = 'logistics_app/customer_detail.html'
    context_object_name = 'customer'

class CustomerCreateView(LoginRequiredMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'logistics_app/customer_form.html'
    success_url = reverse_lazy('logistics_app:customer_list')

class CustomerUpdateView(LoginRequiredMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'logistics_app/customer_form.html'
    success_url = reverse_lazy('logistics_app:customer_list')

class CustomerDeleteView(LoginRequiredMixin, DeleteView):
    model = Customer
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:customer_list')


class SupplierListView(LoginRequiredMixin, ListView):
    model = Supplier
    template_name = 'logistics_app/supplier_list.html'
    context_object_name = 'suppliers'
    paginate_by = 10
    ordering = ['name']

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(contact_person__icontains=query) |
                Q(email__icontains=query) |
                Q(phone_number__icontains=query) |
                Q(address__icontains=query)
            )
        return queryset

class SupplierDetailView(LoginRequiredMixin, DetailView):
    model = Supplier
    template_name = 'logistics_app/supplier_detail.html'
    context_object_name = 'supplier'

class SupplierCreateView(LoginRequiredMixin, CreateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'logistics_app/supplier_form.html'
    success_url = reverse_lazy('logistics_app:supplier_list')

class SupplierUpdateView(LoginRequiredMixin, UpdateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'logistics_app/supplier_form.html'
    success_url = reverse_lazy('logistics_app:supplier_list')

class SupplierDeleteView(LoginRequiredMixin, DeleteView):
    model = Supplier
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:supplier_list')


class WarehouseListView(LoginRequiredMixin, ListView):
    model = Warehouse
    template_name = 'logistics_app/warehouse_list.html'
    context_object_name = 'warehouses'
    paginate_by = 10
    ordering = ['name']

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(address__icontains=query)
            )
        return queryset

class WarehouseDetailView(LoginRequiredMixin, DetailView):
    model = Warehouse
    template_name = 'logistics_app/warehouse_detail.html'
    context_object_name = 'warehouse'

class WarehouseCreateView(LoginRequiredMixin, CreateView):
    model = Warehouse
    form_class = WarehouseForm
    template_name = 'logistics_app/warehouse_form.html'
    success_url = reverse_lazy('logistics_app:warehouse_list')

class WarehouseUpdateView(LoginRequiredMixin, UpdateView):
    model = Warehouse
    form_class = WarehouseForm
    template_name = 'logistics_app/warehouse_form.html'
    success_url = reverse_lazy('logistics_app:warehouse_list')

class WarehouseDeleteView(LoginRequiredMixin, DeleteView):
    model = Warehouse
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:warehouse_list')


class InventoryListView(LoginRequiredMixin, ListView):
    model = Inventory
    template_name = 'logistics_app/inventory_list.html'
    context_object_name = 'inventory_items'
    paginate_by = 10
    ordering = ['product__name']

    def get_queryset(self):
        queryset = super().get_queryset().select_related('product', 'warehouse')
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(product__name__icontains=query) |
                Q(warehouse__name__icontains=query) |
                Q(product__sku__icontains=query)
            )
        warehouse_filter = self.request.GET.get('warehouse')
        if warehouse_filter:
            queryset = queryset.filter(warehouse__pk=warehouse_filter)
        product_filter = self.request.GET.get('product')
        if product_filter:
            queryset = queryset.filter(product__pk=product_filter)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['warehouses'] = Warehouse.objects.all().order_by('name')
        context['products_for_filter'] = Product.objects.all().order_by('name')
        return context

class InventoryDetailView(LoginRequiredMixin, DetailView):
    model = Inventory
    template_name = 'logistics_app/inventory_detail.html'
    context_object_name = 'inventory_item'

class InventoryCreateView(LoginRequiredMixin, CreateView):
    model = Inventory
    form_class = InventoryForm
    template_name = 'logistics_app/inventory_form.html'
    success_url = reverse_lazy('logistics_app:inventory_list')

class InventoryUpdateView(LoginRequiredMixin, UpdateView):
    model = Inventory
    form_class = InventoryForm
    template_name = 'logistics_app/inventory_form.html'
    success_url = reverse_lazy('logistics_app:inventory_list')

class InventoryDeleteView(LoginRequiredMixin, DeleteView):
    model = Inventory
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:inventory_list')


class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'logistics_app/order_list.html'
    context_object_name = 'orders'
    paginate_by = 15
    ordering = ['-order_date']

    def get_queryset(self):
        queryset = super().get_queryset().select_related('customer')
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(order_number__icontains=query) |
                Q(customer__name__icontains=query) |
                Q(notes__icontains=query)
            )
        status_filter = self.request.GET.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['order_status_choices'] = Order.STATUS_CHOICES
        return context

class OrderDetailView(LoginRequiredMixin, DetailView):
    model = Order
    template_name = 'logistics_app/order_detail.html'
    context_object_name = 'order'

class OrderCreateView(LoginRequiredMixin, CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'logistics_app/order_form.html'
    success_url = reverse_lazy('logistics_app:order_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['order_item_formset'] = OrderItemFormSet(self.request.POST, self.request.FILES)
        else:
            context['order_item_formset'] = OrderItemFormSet()
        context['product_choices'] = Product.objects.values_list('id', 'name').order_by('name')
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        order_item_formset = context['order_item_formset']

        with transaction.atomic():
            self.object = form.save()

            if order_item_formset.is_valid():
                order_item_formset.instance = self.object
                order_item_formset.save()
            else:
                return self.form_invalid(form)

        return super().form_valid(form)

    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))

class OrderUpdateView(LoginRequiredMixin, UpdateView):
    model = Order
    form_class = OrderForm
    template_name = 'logistics_app/order_form.html'
    success_url = reverse_lazy('logistics_app:order_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['order_item_formset'] = OrderItemFormSet(self.request.POST, self.request.FILES, instance=self.object)
        else:
            context['order_item_formset'] = OrderItemFormSet(instance=self.object)
        context['product_choices'] = Product.objects.values_list('id', 'name').order_by('name')
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        order_item_formset = context['order_item_formset']

        with transaction.atomic():
            self.object = form.save()

            if order_item_formset.is_valid():
                order_item_formset.instance = self.object
                order_item_formset.save()
            else:
                return self.form_invalid(form)

        return super().form_valid(form)

    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))

class OrderDeleteView(LoginRequiredMixin, DeleteView):
    model = Order
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:order_list')


class ShipmentListView(LoginRequiredMixin, ListView):
    model = Shipment
    template_name = 'logistics_app/shipment_list.html'
    context_object_name = 'shipments'
    paginate_by = 15
    ordering = ['-shipment_date']

    def get_queryset(self):
        queryset = super().get_queryset().select_related('order')
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(shipment_number__icontains=query) |
                Q(order__order_number__icontains=query) |
                Q(destination_address__icontains=query) |
                Q(tracking_number__icontains=query) |
                Q(carrier__icontains=query) |
                Q(notes__icontains=query)
            )
        status_filter = self.request.GET.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        carrier_filter = self.request.GET.get('carrier')
        if carrier_filter:
            queryset = queryset.filter(carrier__iexact=carrier_filter)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['shipment_status_choices'] = Shipment.STATUS_CHOICES
        context['carriers'] = Shipment.objects.values_list('carrier', flat=True).distinct().exclude(carrier__isnull=True).exclude(carrier__exact='').order_by('carrier')
        return context

class ShipmentDetailView(LoginRequiredMixin, DetailView):
    model = Shipment
    template_name = 'logistics_app/shipment_detail.html'
    context_object_name = 'shipment'

class ShipmentCreateView(LoginRequiredMixin, CreateView):
    model = Shipment
    form_class = ShipmentForm
    template_name = 'logistics_app/shipment_form.html'
    success_url = reverse_lazy('logistics_app:shipment_list')

class ShipmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Shipment
    form_class = ShipmentForm
    template_name = 'logistics_app/shipment_form.html'
    success_url = reverse_lazy('logistics_app:shipment_list')

class ShipmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Shipment
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:shipment_list')

class MovementListView(LoginRequiredMixin, ListView):
    model = Movement
    template_name = 'logistics_app/movement_list.html'
    context_object_name = 'movements'
    paginate_by = 10
    ordering = ['-movement_date']

    def get_queryset(self):
        queryset = super().get_queryset().select_related('product', 'from_location', 'to_location', 'order', 'shipment', 'created_by')
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(product__name__icontains=query) |
                Q(from_location__name__icontains=query) |
                Q(to_location__name__icontains=query) |
                Q(notes__icontains=query)
            )
        movement_type_filter = self.request.GET.get('movement_type')
        if movement_type_filter:
            queryset = queryset.filter(movement_type=movement_type_filter)

        from_location_filter = self.request.GET.get('from_location')
        if from_location_filter:
            queryset = queryset.filter(from_location__pk=from_location_filter)

        to_location_filter = self.request.GET.get('to_location')
        if to_location_filter:
            queryset = queryset.filter(to_location__pk=to_location_filter)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['movement_type_choices'] = Movement.TYPE_CHOICES
        context['warehouses'] = Warehouse.objects.all().order_by('name')
        return context

class MovementDetailView(LoginRequiredMixin, DetailView):
    model = Movement
    template_name = 'logistics_app/movement_detail.html'
    context_object_name = 'movement'

class MovementCreateView(LoginRequiredMixin, CreateView):
    model = Movement
    form_class = MovementForm
    template_name = 'logistics_app/movement_form.html'
    success_url = reverse_lazy('logistics_app:movement_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class MovementUpdateView(LoginRequiredMixin, UpdateView):
    model = Movement
    form_class = MovementForm
    template_name = 'logistics_app/movement_form.html'
    success_url = reverse_lazy('logistics_app:movement_list')

class MovementDeleteView(LoginRequiredMixin, DeleteView):
    model = Movement
    template_name = 'logistics_app/confirm_delete.html'
    success_url = reverse_lazy('logistics_app:movement_list')

# Vue de la page d'accueil (Tableau de bord)
class HomePageView(LoginRequiredMixin, TemplateView):
    template_name = 'logistics_app/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_products'] = Product.objects.count()
        context['total_warehouses'] = Warehouse.objects.count()
        context['total_orders_pending'] = Order.objects.filter(status='PENDING').count()
        context['total_shipments_in_transit'] = Shipment.objects.filter(status='IN_TRANSIT').count()
        context['low_stock_products'] = Inventory.objects.filter(quantity__lt=10).select_related('product', 'warehouse')[:5]
        context['recent_orders'] = Order.objects.all().order_by('-order_date')[:5]
        return context