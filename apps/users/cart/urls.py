from django.urls import path
from .views import CartView, AddTocartView, UpdateCartItemView, RemoveCartItemView, ClearCartView


urlpatterns = [
    path('', CartView.as_view(), name='cart'),
    path('add/', AddTocartView.as_view(), name='cart-add'),
    path('item/<int:item_id>/update/', UpdateCartItemView.as_view(), name='cart-update'),
    path('item/<int:item_id>/update/', RemoveCartItemView.as_view(), name='cart-remove'),
    path('clear/', ClearCartView.as_view(), name='cart-clear'),
]