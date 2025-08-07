# logistics_app/models.py

from django.db import models
from django.conf import settings # Important si vous voulez lier au modèle User plus tard

# --- Nouveau Modèle: ProductCategory ---
class ProductCategory(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Nom de la Catégorie")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Catégorie de Produit"
        verbose_name_plural = "Catégories de Produits"
        ordering = ['name']

    def __str__(self):
        return self.name

# --- Mise à jour du Modèle Product ---
class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nom du Produit")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix Unitaire")
    sku = models.CharField(max_length=50, unique=True, blank=True, null=True, verbose_name="SKU (Code Produit)")
    weight = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Poids (kg)")
    volume = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Volume (m³)")
    # Nouveau champ: category
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.SET_NULL, # Si la catégorie est supprimée, les produits associés deviennent null
        null=True,
        blank=True,
        related_name='products',
        verbose_name="Catégorie"
    )
    image = models.ImageField(upload_to='product_images/', blank=True, null=True, verbose_name="Image du Produit")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('logistics_app:product_detail', kwargs={'pk': self.pk})

# --- Autres modèles (gardés tels quels, pour le contexte) ---

class Customer(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nom du Client")
    email = models.EmailField(unique=True, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True, verbose_name="Numéro de Téléphone")
    address = models.TextField(blank=True, null=True, verbose_name="Adresse")
    notes = models.TextField(blank=True, null=True, verbose_name="Notes Supplémentaires")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"
        ordering = ['name']

    def __str__(self):
        return self.name

class Supplier(models.Model):
    name = models.CharField(max_length=200, unique=True, verbose_name="Nom du Fournisseur")
    contact_person = models.CharField(max_length=100, blank=True, null=True, verbose_name="Personne Contact")
    email = models.EmailField(unique=True, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True, verbose_name="Numéro de Téléphone")
    address = models.TextField(blank=True, null=True, verbose_name="Adresse")
    notes = models.TextField(blank=True, null=True, verbose_name="Notes Supplémentaires")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Fournisseur"
        verbose_name_plural = "Fournisseurs"
        ordering = ['name']

    def __str__(self):
        return self.name

class Warehouse(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Nom de l'Entrepôt")
    address = models.TextField(verbose_name="Adresse")
    total_capacity = models.DecimalField(max_digits=10, decimal_places=2, help_text="Capacité totale en m³", verbose_name="Capacité Totale")
    contact_person = models.CharField(max_length=100, blank=True, null=True, verbose_name="Personne Contact")
    phone_number = models.CharField(max_length=20, blank=True, null=True, verbose_name="Numéro de Téléphone")
    notes = models.TextField(blank=True, null=True, verbose_name="Notes Supplémentaires")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Entrepôt"
        verbose_name_plural = "Entrepôts"
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def used_space(self):
        total_used = 0
        for inventory_item in self.inventory_set.filter(quantity__gt=0):
            product_volume_per_unit = inventory_item.product.volume if inventory_item.product.volume is not None else 0
            total_used += inventory_item.quantity * product_volume_per_unit
        return total_used

    @property
    def percentage_occupied(self):
        if self.total_capacity and self.total_capacity > 0:
            return round((self.used_space / self.total_capacity) * 100, 2)
        return 0

class Inventory(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, verbose_name="Entrepôt")
    quantity = models.PositiveIntegerField(verbose_name="Quantité en Stock")
    last_updated = models.DateTimeField(auto_now=True, verbose_name="Dernière Mise à Jour")

    class Meta:
        verbose_name = "Inventaire"
        verbose_name_plural = "Inventaire"
        unique_together = ('product', 'warehouse')
        ordering = ['product__name', 'warehouse__name']

    def __str__(self):
        return f"{self.product.name} @ {self.warehouse.name}: {self.quantity}"

class Order(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'En attente'),
        ('PROCESSING', 'En cours de traitement'),
        ('SHIPPED', 'Expédiée'),
        ('DELIVERED', 'Livrée'),
        ('CANCELLED', 'Annulée'),
    ]
    order_number = models.CharField(max_length=100, unique=True, verbose_name="Numéro de Commande")
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders', verbose_name="Client")
    order_date = models.DateTimeField(auto_now_add=True, verbose_name="Date de Commande")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING', verbose_name="Statut")
    delivery_address = models.TextField(blank=True, null=True, verbose_name="Adresse de Livraison")
    notes = models.TextField(blank=True, null=True, verbose_name="Notes")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"
        ordering = ['-order_date']

    def __str__(self):
        return self.order_number

    @property
    def total_amount(self):
        return sum(item.total_price for item in self.order_items.all())

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items', verbose_name="Commande")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    quantity = models.PositiveIntegerField(verbose_name="Quantité")
    price_at_order = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix à la Commande")

    class Meta:
        verbose_name = "Article de Commande"
        verbose_name_plural = "Articles de Commande"
        unique_together = ('order', 'product')

    def __str__(self):
        return f"{self.quantity} x {self.product.name} for Order {self.order.order_number}"

    @property
    def total_price(self):
        return self.quantity * self.price_at_order

class Shipment(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Planifiée'),
        ('IN_TRANSIT', 'En Transit'),
        ('DELIVERED', 'Livrée'),
        ('DELAYED', 'Retardée'),
        ('EXCEPTION', 'Exception'),
    ]
    shipment_number = models.CharField(max_length=100, unique=True, verbose_name="Numéro d'Expédition")
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, blank=True, related_name='shipments', verbose_name="Commande Associée")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED', verbose_name="Statut")
    carrier = models.CharField(max_length=100, blank=True, null=True, verbose_name="Transporteur")
    tracking_number = models.CharField(max_length=100, unique=True, blank=True, null=True, verbose_name="Numéro de Suivi")
    shipment_date = models.DateTimeField(verbose_name="Date d'Expédition")
    delivery_date_estimated = models.DateTimeField(blank=True, null=True, verbose_name="Date de Livraison Estimée")
    delivery_date_actual = models.DateTimeField(blank=True, null=True, verbose_name="Date de Livraison Réelle")
    origin_address = models.TextField(verbose_name="Adresse d'Origine")
    destination_address = models.TextField(verbose_name="Adresse de Destination")
    notes = models.TextField(blank=True, null=True, verbose_name="Notes")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Expédition"
        verbose_name_plural = "Expéditions"
        ordering = ['-shipment_date']

    def __str__(self):
        return self.shipment_number

class Movement(models.Model):
    TYPE_CHOICES = [
        ('IN', 'Entrée'),
        ('OUT', 'Sortie'),
        ('TRANSFER', 'Transfert'),
    ]
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    quantity = models.IntegerField(verbose_name="Quantité")
    movement_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Type de Mouvement")
    from_location = models.ForeignKey(Warehouse, on_delete=models.SET_NULL, null=True, blank=True, related_name='outgoing_movements', verbose_name="Depuis l'Emplacement")
    to_location = models.ForeignKey(Warehouse, on_delete=models.SET_NULL, null=True, blank=True, related_name='incoming_movements', verbose_name="Vers l'Emplacement")
    movement_date = models.DateTimeField(auto_now_add=True, verbose_name="Date du Mouvement")
    notes = models.TextField(blank=True, null=True, verbose_name="Notes")
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Commande Associée")
    shipment = models.ForeignKey(Shipment, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Expédition Associée")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Créé par")


    class Meta:
        verbose_name = "Mouvement de Stock"
        verbose_name_plural = "Mouvements de Stock"
        ordering = ['-movement_date']

    def __str__(self):
        return f"Mouvement de {self.quantity} x {self.product.name} ({self.movement_type})"

    def clean(self):
        if self.movement_type == 'TRANSFER':
            if not self.from_location or not self.to_location:
                raise models.ValidationError("Pour un transfert, les emplacements d'origine et de destination sont requis.")
            if self.from_location == self.to_location:
                raise models.ValidationError("L'emplacement d'origine ne peut pas être le même que l'emplacement de destination pour un transfert.")
        elif self.movement_type == 'IN':
            if not self.to_location:
                raise models.ValidationError("Pour une entrée, l'emplacement de destination est requis.")
            self.from_location = None
        elif self.movement_type == 'OUT':
            if not self.from_location:
                raise models.ValidationError("Pour une sortie, l'emplacement d'origine est requis.")
            self.to_location = None