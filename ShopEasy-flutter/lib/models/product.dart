/// A product shown in the store.
class Product {
  final int id;
  final String name;
  final String category;
  final double price;
  final String description;
  final String image; // asset path of the product photo
  final double rating;

  const Product({
    required this.id,
    required this.name,
    required this.category,
    required this.price,
    required this.description,
    required this.image,
    required this.rating,
  });
}

/// One line in the shopping cart.
class CartItem {
  final Product product;
  int quantity;

  CartItem({required this.product, this.quantity = 1});

  double get total => product.price * quantity;
}
