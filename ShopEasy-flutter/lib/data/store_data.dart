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
  'Accessories',
  'Clothing',
  'Home',
];

const List<Product> products = [
  Product(
    id: 1,
    name: 'Leather Backpack',
    category: 'Accessories',
    price: 289.0,
    description:
        'Dark green leather backpack with two front pockets, a drawstring top and padded shoulder straps. Fits a 13" laptop.',
    image: 'assets/images/backpack.jpg',
    rating: 4.7,
  ),
  Product(
    id: 2,
    name: 'Classic Sunglasses',
    category: 'Accessories',
    price: 159.0,
    description:
        'Light wooden-style frame sunglasses with UV400 protection lenses. Lightweight and comfortable for all-day wear.',
    image: 'assets/images/sunglasses.jpg',
    rating: 4.4,
  ),
  Product(
    id: 3,
    name: 'Brown Leather Belt',
    category: 'Accessories',
    price: 89.0,
    description:
        'Genuine leather belt with a classic brass buckle. 3.5 cm wide, suitable for jeans and formal trousers.',
    image: 'assets/images/leather_belt.jpg',
    rating: 4.3,
  ),
  Product(
    id: 4,
    name: 'Straw Hat',
    category: 'Accessories',
    price: 119.0,
    description:
        'Woven straw hat with a grey band. Keeps you cool and protects you from the sun on summer days.',
    image: 'assets/images/straw_hat.jpg',
    rating: 4.5,
  ),
  Product(
    id: 5,
    name: 'Navy Shoulder Bag',
    category: 'Accessories',
    price: 249.0,
    description:
        'Soft navy leather shoulder bag with a roomy inside pocket. Simple design that matches any outfit.',
    image: 'assets/images/shoulder_bag.jpg',
    rating: 4.6,
  ),
  Product(
    id: 6,
    name: 'Denim Shirt',
    category: 'Clothing',
    price: 139.0,
    description:
        'Long-sleeve denim shirt with button front and chest pockets. 100% cotton, regular fit.',
    image: 'assets/images/denim_shirt.jpg',
    rating: 4.4,
  ),
  Product(
    id: 7,
    name: 'Mint Sweater',
    category: 'Clothing',
    price: 179.0,
    description:
        'Soft knitted sweater in a fresh mint color. Warm but light, perfect for cool evenings.',
    image: 'assets/images/mint_sweater.jpg',
    rating: 4.6,
  ),
  Product(
    id: 8,
    name: 'Field Jacket',
    category: 'Clothing',
    price: 349.0,
    description:
        'Olive green field jacket with four front pockets and a zip closure. Water-resistant outer layer.',
    image: 'assets/images/field_jacket.jpg',
    rating: 4.8,
  ),
  Product(
    id: 9,
    name: 'Pink T-Shirt',
    category: 'Clothing',
    price: 69.0,
    description:
        'Short-sleeve fitted t-shirt in soft pink, made from breathable cotton. Machine washable.',
    image: 'assets/images/pink_tshirt.jpg',
    rating: 4.2,
  ),
  Product(
    id: 10,
    name: 'Striped Top',
    category: 'Clothing',
    price: 99.0,
    description:
        'Long-sleeve black and white striped top. A timeless piece for a casual look.',
    image: 'assets/images/striped_top.jpg',
    rating: 4.5,
  ),
  Product(
    id: 11,
    name: 'Ceramic Dinner Set',
    category: 'Home',
    price: 219.0,
    description:
        'Set of white ceramic plates and bowls for two people. Dishwasher and microwave safe.',
    image: 'assets/images/ceramic_set.jpg',
    rating: 4.6,
  ),
  Product(
    id: 12,
    name: 'Glass Tea Set',
    category: 'Home',
    price: 159.0,
    description:
        'Glass teapot with a built-in infuser and two matching cups. Watch your tea brew!',
    image: 'assets/images/glass_tea_set.jpg',
    rating: 4.7,
  ),
  Product(
    id: 13,
    name: 'Stone Mug',
    category: 'Home',
    price: 39.0,
    description:
        'Hand-made ceramic mug in a calm grey color. Holds 350 ml of your favorite coffee or tea.',
    image: 'assets/images/stone_mug.jpg',
    rating: 4.3,
  ),
  Product(
    id: 14,
    name: 'Succulent Planters',
    category: 'Home',
    price: 129.0,
    description:
        'Set of glass and wood planters with small succulents. Adds a natural touch to your desk or shelf.',
    image: 'assets/images/succulent_planters.jpg',
    rating: 4.5,
  ),
  Product(
    id: 15,
    name: 'Wooden Side Table',
    category: 'Home',
    price: 399.0,
    description:
        'Small round side table made of natural wood with three legs. Great next to a sofa or bed.',
    image: 'assets/images/side_table.jpg',
    rating: 4.8,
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
