# متجر سهل | ShopEasy 🛍️

> [العربية](#العربية) | [English](#english)

<p align="center">
  <img src="screenshots/01_splash.png" width="200"/>
  <img src="screenshots/08_products.png" width="200"/>
  <img src="screenshots/11_product_details.png" width="200"/>
  <img src="screenshots/13_cart.png" width="200"/>
</p>

## 🎬 فيديو التشغيل | Demo Video

**Google Drive:** [▶️ مشاهدة الفيديو / Watch the video](https://drive.google.com/file/d/1L-K4Xq80Tp5N78A2HM2Sp-wZYRXzMzNv/view?usp=drivesdk)

---

<div dir="rtl">

## العربية

### اسم التطبيق واسم الطالبة
- **اسم التطبيق:** متجر سهل (ShopEasy)
- **اسم الطالبة:** نوره أحمد

### فكرة التطبيق
**متجر إلكتروني مصغر** مكتوب بـ Flutter. يعرض التطبيق مجموعة من المنتجات بصور حقيقية (إكسسوارات، ملابس، أدوات منزلية)، ويستطيع المستخدم فتح تفاصيل أي منتج، وإضافته إلى السلة، ثم إتمام الطلب وتأكيده.

### قائمة الشاشات
| # | الشاشة | المحتوى |
|---|--------|---------|
| 1 | الشاشة الافتتاحية | اسم التطبيق واسم الطالبة بالعربي والإنجليزي مع حركة (Animation) |
| 2 | تسجيل الدخول | اسم المستخدم وكلمة المرور، ورابط لإنشاء حساب |
| 3 | إنشاء حساب | اسم المستخدم وكلمة المرور وتأكيدها |
| 4 | المنتجات | شبكة المنتجات مع البحث والتصفية حسب التصنيف وعدد عناصر السلة |
| 5 | تفاصيل المنتج | صورة المنتج واسمه وتصنيفه وسعره وتقييمه ووصفه واختيار الكمية |
| 6 | السلة | المنتجات المختارة، تعديل الكمية، الحذف مع رسالة تأكيد، والإجمالي |
| 7 | ملخص الطلب | قائمة العناصر، رسوم التوصيل، العنوان ورقم الجوال وطريقة الدفع |
| 8 | تأكيد الطلب | رقم الطلب وعدد العناصر وطريقة الدفع والعنوان والمبلغ الإجمالي |

> يحتوي التطبيق على **5 شاشات بعد تسجيل الدخول**.

### طريقة عمل التطبيق والتنقل بين الشاشات
1. تظهر **الشاشة الافتتاحية** لمدة 4 ثوانٍ ثم تنتقل تلقائيًا إلى **تسجيل الدخول**.
2. من شاشة الدخول يضغط المستخدم "Create one" لفتح **إنشاء حساب**. تُحفظ الحسابات في متغير من نوع `Map<String, String>` داخل الذاكرة فقط أثناء تشغيل التطبيق، دون قاعدة بيانات أو تخزين دائم. بعد إنشاء الحساب يرجع المستخدم إلى شاشة الدخول واسم المستخدم مكتوب مسبقًا.
3. تظهر رسالة خطأ واضحة باللون الأحمر في الحالات التالية:
   - **حقل فارغ:** "Please fill in all fields."
   - **اسم مستخدم مسجّل مسبقًا:** "This username is already registered."
   - **بيانات دخول غير صحيحة:** "Wrong username or password."
4. بعد الدخول تُفتح **شاشة المنتجات** ويُمرَّر لها اسم المستخدم لعرض الترحيب.
5. الضغط على منتج ينقل **كائن المنتج المختار** (`Product`) إلى **شاشة التفاصيل**، فتعرض صورته واسمه وسعره ووصفه.
6. زر "Add to Cart" يضيف المنتج بالكمية المختارة إلى السلة، وأيقونة السلة في الأعلى تعرض عدد العناصر.
7. **شاشة السلة** تعرض المنتجات وتسمح بتغيير الكمية أو الحذف، ثم زر "Checkout" ينقل **قائمة العناصر والإجمالي** إلى **ملخص الطلب**.
8. في **ملخص الطلب** يكتب المستخدم العنوان ورقم الجوال ويختار طريقة الدفع، ثم "Confirm Order" ينقل **رقم الطلب والمبلغ والعنوان وطريقة الدفع** إلى **شاشة تأكيد الطلب**.
9. زر "Back to Shop" يرجع إلى المنتجات، وزر تسجيل الخروج (أعلى اليسار) يرجع إلى شاشة الدخول بعد رسالة تأكيد.

### الهوية البصرية
- لون أساسي موحد (بنفسجي `#6A1B9A`) مستخدم في كل الشاشات عبر `ThemeData` و Material 3.
- أيقونات مناسبة لفكرة المتجر (حقيبة تسوق، سلة، دفع...) وصور حقيقية للمنتجات.
- عنوان واضح في شريط الأعلى (AppBar) لكل شاشة.

### الميزات الإضافية وطريقة عملها
1. **البحث 🔍:** حقل في أعلى شاشة المنتجات، يتم تصفية المنتجات أثناء الكتابة حسب الاسم.
2. **التصفية حسب التصنيف 🏷️:** أزرار (All, Accessories, Clothing, Home)، وتعمل مع البحث في نفس الوقت.
3. **رسالة تأكيد قبل الحذف 🗑️:** عند الضغط على أيقونة الحذف في السلة تظهر نافذة "Remove item?" ولا يُحذف المنتج إلا بعد الضغط على "Remove".
4. **الوضع الليلي 🌙:** زر القمر/الشمس في أعلى كل شاشة يبدّل بين الوضع الفاتح والداكن للتطبيق كله باستخدام `ValueNotifier<ThemeMode>`.
5. **الحركة (Animation) ✨:** حركة تكبير وظهور في الشاشة الافتتاحية وشاشة تأكيد الطلب، وانتقال `Hero` لصورة المنتج من القائمة إلى التفاصيل.

### طريقة التشغيل
```bash
flutter pub get
flutter run
```

</div>

---

## English

### App name & student name
- **App name:** ShopEasy (متجر سهل)
- **Student name:** Noura Ahmed

### App idea
A **mini online store** built with Flutter. The app shows products with real photos from three categories (Accessories, Clothing, Home). The user can open the details of any product, add it to the cart, and then check out and confirm the order.

### Screens
| # | Screen | Content |
|---|--------|---------|
| 1 | Splash | App name and student name in Arabic and English, with an animation |
| 2 | Sign In | Username and password, link to create an account |
| 3 | Create Account | Username, password and password confirmation |
| 4 | Products | Product grid with search, category filter and a cart badge |
| 5 | Product Details | Image, name, category, price, rating, description, quantity picker |
| 6 | My Cart | Selected products, change quantity, delete with confirmation, total |
| 7 | Order Summary | Item list, delivery fee, address, phone and payment method |
| 8 | Order Confirmed | Order number, item count, payment method, address and total |

> The app has **5 screens after sign-in**.

### How the app works & navigation
1. The **Splash** screen is shown for 4 seconds, then the app opens **Sign In**.
2. On Sign In, tap "Create one" to open **Create Account**. Accounts are kept in a `Map<String, String>` in memory only while the app is running (no database and no permanent storage). After registering, the user goes back to Sign In with the username already filled in.
3. A clear red message is shown in these cases:
   - **Empty field:** "Please fill in all fields."
   - **Username already registered:** "This username is already registered."
   - **Wrong sign-in data:** "Wrong username or password."
4. After signing in, the **Products** screen opens and receives the username to greet the user.
5. Tapping a product passes the selected **`Product` object** to **Product Details**, which shows its image, name, price and description.
6. "Add to Cart" adds the product with the chosen quantity. The cart icon shows how many items are in the cart.
7. **My Cart** lets the user change quantities or remove items. "Checkout" passes the **list of items and the total** to **Order Summary**.
8. On **Order Summary** the user enters the address and phone, picks a payment method and taps "Confirm Order". This passes the **order number, total, address and payment method** to **Order Confirmed**.
9. "Back to Shop" returns to the products. The sign-out button (top left) returns to Sign In after a confirmation.

### Visual identity
- One main brand color (purple `#6A1B9A`) used on every screen through `ThemeData` and Material 3.
- Icons that fit a store (shopping bag, cart, payment...) and real product photos.
- A clear title in the AppBar of every screen.

### Extra features and how they work
1. **Search 🔍:** a search field at the top of the Products screen filters products by name while you type.
2. **Filter by category 🏷️:** chips (All, Accessories, Clothing, Home). They work together with the search.
3. **Confirmation before delete 🗑️:** tapping the delete icon in the cart opens a "Remove item?" dialog. The item is removed only after tapping "Remove".
4. **Dark mode 🌙:** the moon/sun button at the top of every screen switches the whole app between light and dark themes using a `ValueNotifier<ThemeMode>`.
5. **Animation ✨:** scale and fade animations on the Splash and Order Confirmed screens, and a `Hero` transition of the product image from the list to the details screen.

### Run the app
```bash
flutter pub get
flutter run
```

### Image credits
Product photos come from the open-source [`shrine_images`](https://pub.dev/packages/shrine_images) package (Apache License 2.0), saved in `assets/images/`.

---

## 📸 Screenshots

| Splash | Sign In | Empty field error | Create Account |
|:---:|:---:|:---:|:---:|
| <img src="screenshots/01_splash.png" width="180"/> | <img src="screenshots/02_login.png" width="180"/> | <img src="screenshots/03_error_empty_fields.png" width="180"/> | <img src="screenshots/04_register.png" width="180"/> |

| Account created | Username taken error | Wrong login error | Products |
|:---:|:---:|:---:|:---:|
| <img src="screenshots/05_account_created.png" width="180"/> | <img src="screenshots/06_error_username_taken.png" width="180"/> | <img src="screenshots/07_error_wrong_login.png" width="180"/> | <img src="screenshots/08_products.png" width="180"/> |

| Search | Category filter | Product Details | Added to cart |
|:---:|:---:|:---:|:---:|
| <img src="screenshots/09_search.png" width="180"/> | <img src="screenshots/10_filter_category.png" width="180"/> | <img src="screenshots/11_product_details.png" width="180"/> | <img src="screenshots/12_added_to_cart.png" width="180"/> |

| My Cart | Delete confirmation | Order Summary | Order Confirmed |
|:---:|:---:|:---:|:---:|
| <img src="screenshots/13_cart.png" width="180"/> | <img src="screenshots/14_delete_confirmation.png" width="180"/> | <img src="screenshots/15_order_summary.png" width="180"/> | <img src="screenshots/16_order_confirmed.png" width="180"/> |

| Dark mode |
|:---:|
| <img src="screenshots/17_dark_mode.png" width="180"/> |
