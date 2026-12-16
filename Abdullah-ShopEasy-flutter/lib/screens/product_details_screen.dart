import 'package:flutter/material.dart';

import '../data/store_data.dart';
import '../main.dart';
import '../models/product.dart';
import 'cart_screen.dart';
import 'login_screen.dart';

/// Screen 2: the details of the product that was tapped.
/// The selected [product] is passed in from the products screen.
class ProductDetailsScreen extends StatefulWidget {
  final Product product;

  const ProductDetailsScreen({super.key, required this.product});

  @override
  State<ProductDetailsScreen> createState() => _ProductDetailsScreenState();
}

class _ProductDetailsScreenState extends State<ProductDetailsScreen> {
  int _quantity = 1;

  void _addToCart() {
    addToCart(widget.product, _quantity);
    setState(() {});
    showMessage(
      context,
      '$_quantity × ${widget.product.name} added to the cart.',
      error: false,
    );
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.product;
    final scheme = Theme.of(context).colorScheme;
    final text = Theme.of(context).textTheme;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Product Details'),
        actions: [
          const ThemeToggleButton(),
          IconButton(
            tooltip: 'Cart',
            onPressed: () async {
              await Navigator.of(context).push(
                MaterialPageRoute(builder: (_) => const CartScreen()),
              );
              setState(() {});
            },
            icon: Badge(
              isLabelVisible: cartCount > 0,
              label: Text('$cartCount'),
              child: const Icon(Icons.shopping_cart),
            ),
          ),
        ],
      ),
      body: ListView(
        children: [
          Hero(
            tag: 'product-${p.id}',
            child: Container(
              height: 260,
              color: p.color.withValues(alpha: 0.18),
              child: Icon(p.icon, size: 150, color: p.color),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(20),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Chip(
                  avatar: const Icon(Icons.category, size: 18),
                  label: Text(p.category),
                ),
                const SizedBox(height: 8),
                Text(p.name,
                    style:
                        text.headlineSmall?.copyWith(fontWeight: FontWeight.bold)),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Text(
                      '${p.price.toStringAsFixed(2)} SAR',
                      style: text.titleLarge?.copyWith(
                        color: scheme.primary,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const Spacer(),
                    const Icon(Icons.star, color: Colors.amber),
                    const SizedBox(width: 4),
                    Text('${p.rating} / 5', style: text.titleMedium),
                  ],
                ),
                const Divider(height: 32),
                Text('Description',
                    style:
                        text.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                const SizedBox(height: 6),
                Text(p.description, style: text.bodyLarge),
                const Divider(height: 32),
                Row(
                  children: [
                    Text('Quantity',
                        style: text.titleMedium
                            ?.copyWith(fontWeight: FontWeight.bold)),
                    const Spacer(),
                    IconButton.filledTonal(
                      onPressed: _quantity > 1
                          ? () => setState(() => _quantity--)
                          : null,
                      icon: const Icon(Icons.remove),
                    ),
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 16),
                      child: Text('$_quantity', style: text.titleLarge),
                    ),
                    IconButton.filledTonal(
                      onPressed: () => setState(() => _quantity++),
                      icon: const Icon(Icons.add),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: FilledButton.icon(
            onPressed: _addToCart,
            icon: const Icon(Icons.add_shopping_cart),
            label: Text(
                'Add to Cart  •  ${(p.price * _quantity).toStringAsFixed(2)} SAR'),
          ),
        ),
      ),
    );
  }
}
