import 'package:flutter/material.dart';

import '../models/product.dart';

/// In-memory accounts: username -> password.
/// Kept only while the app is running (no database, no permanent storage).
final Map<String, String> accounts = {};

/// In-memory shopping cart, shared by all screens.
final List<CartItem> cart = [];

/// The username of the person currently signed in.
String currentUser = '';

const List<String> categories = [
  'All',
  'Electronics',
  'Fashion',
  'Home',
  'Sports',
];

const List<Product> products = [
  Product(
    id: 1,
    name: 'Wireless Headphones',
    category: 'Electronics',
    price: 249.0,
    description:
        'Over-ear Bluetooth headphones with active noise cancelling, '
        '30 hours of battery life and a foldable design for travel.',
    icon: Icons.headphones,
    color: Color(0xFF5C6BC0),
    rating: 4.7,
  ),
  Product(
    id: 2,
    name: 'Smart Watch',
    category: 'Electronics',
    price: 399.0,
    description:
        'Fitness smart watch with heart-rate monitor, step counter, '
        'sleep tracking and notifications from your phone.',
    icon: Icons.watch,
    color: Color(0xFF26A69A),
    rating: 4.5,
  ),
  Product(
    id: 3,
    name: 'Phone Power Bank',
    category: 'Electronics',
    price: 89.0,
    description:
        '10,000 mAh portable power bank with fast charging and two USB '
        'ports. Small enough to carry in your pocket.',
    icon: Icons.battery_charging_full,
    color: Color(0xFFFFA726),
    rating: 4.3,
  ),
  Product(
    id: 4,
    name: 'Classic T-Shirt',
    category: 'Fashion',
    price: 59.0,
    description:
        '100% cotton t-shirt with a soft feel and a regular fit. '
        'Available in many colors, machine washable.',
    icon: Icons.checkroom,
    color: Color(0xFFEF5350),
    rating: 4.2,
  ),
  Product(
    id: 5,
    name: 'Running Shoes',
    category: 'Sports',
    price: 299.0,
    description:
        'Lightweight running shoes with a breathable upper and a '
        'cushioned sole for daily runs and long walks.',
    icon: Icons.directions_run,
    color: Color(0xFF42A5F5),
    rating: 4.8,
  ),
  Product(
    id: 6,
    name: 'Backpack',
    category: 'Fashion',
    price: 149.0,
    description:
        'Water-resistant backpack with a padded laptop pocket (15"), '
        'two side bottle pockets and comfortable straps.',
    icon: Icons.backpack,
    color: Color(0xFF8D6E63),
    rating: 4.6,
  ),
  Product(
    id: 7,
    name: 'Coffee Maker',
    category: 'Home',
    price: 329.0,
    description:
        'Drip coffee maker that brews up to 10 cups, with a keep-warm '
        'plate and a reusable filter.',
    icon: Icons.coffee_maker,
    color: Color(0xFF6D4C41),
    rating: 4.4,
  ),
  Product(
    id: 8,
    name: 'Desk Lamp',
    category: 'Home',
    price: 79.0,
    description:
        'LED desk lamp with three brightness levels and an adjustable '
        'arm. Gentle on the eyes for long study sessions.',
    icon: Icons.light,
    color: Color(0xFFFFCA28),
    rating: 4.1,
  ),
  Product(
    id: 9,
    name: 'Football',
    category: 'Sports',
    price: 69.0,
    description:
        'Size 5 match football with durable stitching, suitable for '
        'grass and artificial turf.',
    icon: Icons.sports_soccer,
    color: Color(0xFF66BB6A),
    rating: 4.5,
  ),
  Product(
    id: 10,
    name: 'Yoga Mat',
    category: 'Sports',
    price: 99.0,
    description:
        'Non-slip yoga mat, 6 mm thick, with a carrying strap. '
        'Great for yoga, stretching and home workouts.',
    icon: Icons.self_improvement,
    color: Color(0xFFAB47BC),
    rating: 4.6,
  ),
];

/// Adds a product to the cart, or increases its quantity if already there.
void addToCart(Product product, int quantity) {
  for (final item in cart) {
    if (item.product.id == product.id) {
      item.quantity += quantity;
      return;
    }
  }
  cart.add(CartItem(product: product, quantity: quantity));
}

int get cartCount => cart.fold(0, (sum, item) => sum + item.quantity);

double get cartTotal => cart.fold(0.0, (sum, item) => sum + item.total);
