import 'package:flutter/material.dart';

import '../data/store_data.dart';
import '../main.dart';
import '../models/product.dart';
import 'login_screen.dart';
import 'order_success_screen.dart';

/// Screen 4: order summary. The user checks the items, enters the
/// delivery address, picks a payment method and confirms the order.
class CheckoutScreen extends StatefulWidget {
  final List<CartItem> items;
  final double total;

  const CheckoutScreen({super.key, required this.items, required this.total});

  @override
  State<CheckoutScreen> createState() => _CheckoutScreenState();
}

class _CheckoutScreenState extends State<CheckoutScreen> {
  static const double deliveryFee = 15;

  final _address = TextEditingController();
  final _phone = TextEditingController();
  String _payment = 'Cash on delivery';

  double get _grandTotal => widget.total + deliveryFee;

  void _placeOrder() {
    if (_address.text.trim().isEmpty || _phone.text.trim().isEmpty) {
      showMessage(context, 'Please enter the address and phone number.');
      return;
    }
    final orderNumber = 'SE-${DateTime.now().millisecondsSinceEpoch % 1000000}';
    final itemCount = widget.items.fold(0, (sum, i) => sum + i.quantity);
    final total = _grandTotal;
    final payment = _payment;
    final address = _address.text.trim();

    cart.clear();
    Navigator.of(context).pushAndRemoveUntil(
      MaterialPageRoute(
        builder: (_) => OrderSuccessScreen(
          orderNumber: orderNumber,
          itemCount: itemCount,
          total: total,
          paymentMethod: payment,
          address: address,
        ),
      ),
      (route) => route.isFirst, // keep the products screen underneath
    );
  }

  @override
  void dispose() {
    _address.dispose();
    _phone.dispose();
    super.dispose();
  }

  Widget _row(String label, String value, {bool bold = false}) {
    final style = TextStyle(
      fontSize: bold ? 18 : 15,
      fontWeight: bold ? FontWeight.bold : FontWeight.normal,
    );
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 3),
      child: Row(
        children: [
          Expanded(child: Text(label, style: style)),
          Text(value, style: style),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final text = Theme.of(context).textTheme;
    return Scaffold(
      appBar: AppBar(
        title: const Text('Order Summary'),
        actions: const [ThemeToggleButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text('Items',
              style: text.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
          const SizedBox(height: 6),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(14),
              child: Column(
                children: [
                  for (final item in widget.items)
                    _row('${item.quantity} × ${item.product.name}',
                        '${item.total.toStringAsFixed(2)} SAR'),
                  const Divider(),
                  _row('Subtotal', '${widget.total.toStringAsFixed(2)} SAR'),
                  _row('Delivery', '${deliveryFee.toStringAsFixed(2)} SAR'),
                  const Divider(),
                  _row('Total', '${_grandTotal.toStringAsFixed(2)} SAR',
                      bold: true),
                ],
              ),
            ),
          ),
          const SizedBox(height: 16),
          Text('Delivery details',
              style: text.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
          const SizedBox(height: 8),
          TextField(
            controller: _address,
            decoration: const InputDecoration(
              labelText: 'Delivery address',
              prefixIcon: Icon(Icons.location_on),
            ),
          ),
          const SizedBox(height: 12),
          TextField(
            controller: _phone,
            keyboardType: TextInputType.phone,
            decoration: const InputDecoration(
              labelText: 'Phone number',
              prefixIcon: Icon(Icons.phone),
            ),
          ),
          const SizedBox(height: 16),
          Text('Payment method',
              style: text.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
          RadioGroup<String>(
            groupValue: _payment,
            onChanged: (v) => setState(() => _payment = v!),
            child: const Column(
              children: [
                RadioListTile<String>(
                  value: 'Cash on delivery',
                  title: Text('Cash on delivery'),
                  secondary: Icon(Icons.payments),
                ),
                RadioListTile<String>(
                  value: 'Credit card',
                  title: Text('Credit card'),
                  secondary: Icon(Icons.credit_card),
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
            onPressed: _placeOrder,
            icon: const Icon(Icons.check_circle),
            label: Text('Confirm Order  •  ${_grandTotal.toStringAsFixed(2)} SAR'),
          ),
        ),
      ),
    );
  }
}
