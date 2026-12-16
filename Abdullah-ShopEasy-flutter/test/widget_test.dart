import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shop_easy/data/store_data.dart';
import 'package:shop_easy/screens/login_screen.dart';

void main() {
  testWidgets('Login shows an error for empty fields and wrong data',
      (tester) async {
    accounts.clear();
    await tester.pumpWidget(const MaterialApp(home: LoginScreen()));

    await tester.tap(find.widgetWithText(FilledButton, 'Sign In'));
    await tester.pump();
    expect(find.text('Please fill in all fields.'), findsOneWidget);

    await tester.enterText(find.byType(TextField).at(0), 'ali');
    await tester.enterText(find.byType(TextField).at(1), '1234');
    await tester.tap(find.widgetWithText(FilledButton, 'Sign In'));
    await tester.pump();
    expect(find.text('Wrong username or password.'), findsOneWidget);
  });

  test('Cart adds quantities of the same product together', () {
    cart.clear();
    addToCart(products.first, 1);
    addToCart(products.first, 2);
    expect(cart.length, 1);
    expect(cartCount, 3);
    expect(cartTotal, products.first.price * 3);
  });
}
