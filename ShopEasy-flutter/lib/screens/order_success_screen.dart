import 'package:flutter/material.dart';

/// Screen 5: the order was placed. Shows the order number and details
/// that were passed from the checkout screen.
class OrderSuccessScreen extends StatefulWidget {
  final String orderNumber;
  final int itemCount;
  final double total;
  final String paymentMethod;
  final String address;

  const OrderSuccessScreen({
    super.key,
    required this.orderNumber,
    required this.itemCount,
    required this.total,
    required this.paymentMethod,
    required this.address,
  });

  @override
  State<OrderSuccessScreen> createState() => _OrderSuccessScreenState();
}

class _OrderSuccessScreenState extends State<OrderSuccessScreen>
    with SingleTickerProviderStateMixin {
  late final AnimationController _controller = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 900),
  )..forward();

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  Widget _info(IconData icon, String label, String value) => ListTile(
        leading: Icon(icon),
        title: Text(label),
        trailing: Text(value,
            style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15)),
      );

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Scaffold(
      appBar: AppBar(
        title: const Text('Order Confirmed'),
        automaticallyImplyLeading: false,
      ),
      body: Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 460),
            child: Column(
              children: [
                ScaleTransition(
                  scale: CurvedAnimation(
                      parent: _controller, curve: Curves.elasticOut),
                  child: const CircleAvatar(
                    radius: 56,
                    backgroundColor: Colors.green,
                    child: Icon(Icons.check, size: 70, color: Colors.white),
                  ),
                ),
                const SizedBox(height: 20),
                Text(
                  'Thank you for your order!',
                  textAlign: TextAlign.center,
                  style: Theme.of(context)
                      .textTheme
                      .headlineSmall
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
                const SizedBox(height: 6),
                const Text(
                  'Your order has been placed and will arrive in 2-3 days.',
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 20),
                Card(
                  child: Column(
                    children: [
                      _info(Icons.receipt_long, 'Order number',
                          widget.orderNumber),
                      _info(Icons.shopping_bag, 'Items', '${widget.itemCount}'),
                      _info(Icons.payments, 'Payment', widget.paymentMethod),
                      _info(Icons.location_on, 'Address', widget.address),
                      ListTile(
                        leading: Icon(Icons.attach_money, color: scheme.primary),
                        title: const Text('Total paid'),
                        trailing: Text(
                          '${widget.total.toStringAsFixed(2)} SAR',
                          style: TextStyle(
                            fontWeight: FontWeight.bold,
                            fontSize: 17,
                            color: scheme.primary,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 24),
                FilledButton.icon(
                  onPressed: () => Navigator.of(context).pop(),
                  icon: const Icon(Icons.storefront),
                  label: const Text('Back to Shop'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
