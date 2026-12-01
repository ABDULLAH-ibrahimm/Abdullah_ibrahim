/* =========================================================
   Sidr Bakery – Main Script
   Internet Programming (503416) – Assignment 1, Part A
   Features:
     1. Mobile navigation menu + active page link
     2. Shopping cart (add / remove / quantity / total, saved in localStorage)
     3. Product filter, search and sort
     4. Contact form validation with live feedback
     5. Testimonials slider, FAQ accordion, animated counters
     6. Open / closed status, back-to-top button, toast messages
   ========================================================= */

"use strict";

document.addEventListener("DOMContentLoaded", function () {
  initNavigation();
  initCart();
  initProductFilters();
  initContactForm();
  initTestimonials();
  initAccordion();
  initCounters();
  initOpenStatus();
  initBackToTop();
  document.getElementById("year").textContent = new Date().getFullYear();
});

/* ---------- Helper: show a short message at the bottom of the screen ---------- */
let toastTimer;
function showToast(message) {
  const toast = document.getElementById("toast");
  toast.textContent = message;
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(function () {
    toast.classList.remove("show");
  }, 2500);
}

/* ---------- 1. Navigation ---------- */
function initNavigation() {
  const toggle = document.getElementById("navToggle");
  const nav = document.getElementById("mainNav");
  const currentPage = document.body.dataset.page;

  // Highlight the link of the current page
  nav.querySelectorAll("a").forEach(function (link) {
    if (link.dataset.page === currentPage) {
      link.classList.add("active");
      link.setAttribute("aria-current", "page");
    }
  });

  // Open / close the menu on small screens
  toggle.addEventListener("click", function () {
    const isOpen = nav.classList.toggle("open");
    toggle.classList.toggle("open", isOpen);
    toggle.setAttribute("aria-expanded", isOpen);
    toggle.setAttribute("aria-label", isOpen ? "Close menu" : "Open menu");
  });
}

/* ---------- 2. Shopping cart ---------- */
const CART_KEY = "sidrBakeryCart";
let cart = [];

function loadCart() {
  try {
    cart = JSON.parse(localStorage.getItem(CART_KEY)) || [];
  } catch (e) {
    cart = [];
  }
}

function saveCart() {
  try {
    localStorage.setItem(CART_KEY, JSON.stringify(cart));
  } catch (e) {
    /* storage not available – the cart still works for this page */
  }
}

function formatPrice(value) {
  return value.toFixed(3) + " OMR";
}

function addToCart(name, price) {
  const existing = cart.find(function (item) { return item.name === name; });
  if (existing) {
    existing.qty += 1;
  } else {
    cart.push({ name: name, price: price, qty: 1 });
  }
  saveCart();
  renderCart();
  showToast(name + " added to cart");
}

function changeQty(name, delta) {
  const item = cart.find(function (i) { return i.name === name; });
  if (!item) return;
  item.qty += delta;
  if (item.qty <= 0) {
    cart = cart.filter(function (i) { return i.name !== name; });
  }
  saveCart();
  renderCart();
}

function renderCart() {
  const list = document.getElementById("cartItems");
  const empty = document.getElementById("cartEmpty");
  const count = document.getElementById("cartCount");
  const totalEl = document.getElementById("cartTotal");

  list.innerHTML = "";
  let total = 0;
  let items = 0;

  cart.forEach(function (item) {
    total += item.price * item.qty;
    items += item.qty;

    const li = document.createElement("li");
    li.className = "cart-item";

    const info = document.createElement("div");
    const nameEl = document.createElement("div");
    nameEl.className = "cart-item-name";
    nameEl.textContent = item.name;
    const priceEl = document.createElement("div");
    priceEl.className = "cart-item-price";
    priceEl.textContent = formatPrice(item.price) + " × " + item.qty + " = " + formatPrice(item.price * item.qty);
    info.append(nameEl, priceEl);

    const qty = document.createElement("div");
    qty.className = "qty";
    const minus = document.createElement("button");
    minus.textContent = "−";
    minus.setAttribute("aria-label", "Decrease " + item.name);
    minus.addEventListener("click", function () { changeQty(item.name, -1); });
    const num = document.createElement("span");
    num.textContent = item.qty;
    const plus = document.createElement("button");
    plus.textContent = "+";
    plus.setAttribute("aria-label", "Increase " + item.name);
    plus.addEventListener("click", function () { changeQty(item.name, 1); });
    qty.append(minus, num, plus);

    li.append(info, qty);
    list.appendChild(li);
  });

  empty.style.display = cart.length ? "none" : "block";
  totalEl.textContent = formatPrice(total);
  count.textContent = items;
  count.classList.remove("bump");
  void count.offsetWidth; // restart the animation
  count.classList.add("bump");
}

function openCart(open) {
  document.getElementById("cartDrawer").classList.toggle("open", open);
  document.getElementById("cartDrawer").setAttribute("aria-hidden", !open);
  document.getElementById("overlay").classList.toggle("show", open);
}

function initCart() {
  loadCart();
  renderCart();

  document.querySelectorAll(".add-to-cart").forEach(function (button) {
    button.addEventListener("click", function () {
      const card = button.closest(".product-card");
      addToCart(card.dataset.name, parseFloat(card.dataset.price));
      button.textContent = "Added ✓";
      button.classList.add("added");
      setTimeout(function () {
        button.textContent = "Add to Cart";
        button.classList.remove("added");
      }, 1200);
    });
  });

  document.getElementById("cartBtn").addEventListener("click", function () { openCart(true); });
  document.getElementById("cartClose").addEventListener("click", function () { openCart(false); });
  document.getElementById("overlay").addEventListener("click", function () { openCart(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") openCart(false);
  });

  document.getElementById("clearCartBtn").addEventListener("click", function () {
    if (cart.length && confirm("Remove all items from your cart?")) {
      cart = [];
      saveCart();
      renderCart();
    }
  });

  document.getElementById("checkoutBtn").addEventListener("click", function () {
    if (!cart.length) {
      showToast("Your cart is empty");
      return;
    }
    const total = cart.reduce(function (sum, i) { return sum + i.price * i.qty; }, 0);
    cart = [];
    saveCart();
    renderCart();
    openCart(false);
    showToast("Thank you! Order of " + formatPrice(total) + " placed for pick-up.");
  });
}

/* ---------- 3. Product filter, search and sort ---------- */
function initProductFilters() {
  const grid = document.getElementById("productGrid");
  if (!grid) return; // only on the Products page

  const cards = Array.from(grid.querySelectorAll(".product-card"));
  const originalOrder = cards.slice();
  const buttons = document.querySelectorAll(".filter-btn");
  const search = document.getElementById("searchInput");
  const sort = document.getElementById("sortSelect");
  const resultCount = document.getElementById("resultCount");
  const noResults = document.getElementById("noResults");
  let activeFilter = "all";

  function update() {
    const term = search.value.trim().toLowerCase();
    let visible = 0;

    // Sort
    let ordered = originalOrder.slice();
    if (sort.value === "price-asc") {
      ordered.sort(function (a, b) { return a.dataset.price - b.dataset.price; });
    } else if (sort.value === "price-desc") {
      ordered.sort(function (a, b) { return b.dataset.price - a.dataset.price; });
    } else if (sort.value === "name") {
      ordered.sort(function (a, b) { return a.dataset.name.localeCompare(b.dataset.name); });
    }
    ordered.forEach(function (card) { grid.appendChild(card); });

    // Filter + search
    cards.forEach(function (card) {
      const matchCategory = activeFilter === "all" || card.dataset.category === activeFilter;
      const matchSearch = card.textContent.toLowerCase().includes(term);
      const show = matchCategory && matchSearch;
      card.classList.toggle("hide", !show);
      if (show) visible++;
    });

    resultCount.textContent = "Showing " + visible + " of " + cards.length + " products";
    noResults.hidden = visible !== 0;
  }

  buttons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      buttons.forEach(function (b) { b.classList.remove("active"); });
      btn.classList.add("active");
      activeFilter = btn.dataset.filter;
      update();
    });
  });
  search.addEventListener("input", update);
  sort.addEventListener("change", update);
  update();
}

/* ---------- 4. Contact form validation ---------- */
function initContactForm() {
  const form = document.getElementById("contactForm");
  if (!form) return; // only on the Contact page

  const fields = {
    name: document.getElementById("name"),
    email: document.getElementById("email"),
    phone: document.getElementById("phone"),
    subject: document.getElementById("subject"),
    message: document.getElementById("message")
  };
  const charCount = document.getElementById("charCount");
  const success = document.getElementById("formSuccess");

  // Each rule returns an error message, or "" when the value is valid
  const rules = {
    name: function (v) {
      if (v === "") return "Please enter your name.";
      if (!/^[A-Za-z؀-ۿ\s'-]{3,50}$/.test(v)) return "Name must be 3–50 letters.";
      return "";
    },
    email: function (v) {
      if (v === "") return "Please enter your email.";
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return "Please enter a valid email address.";
      return "";
    },
    phone: function (v) {
      if (v === "") return ""; // optional
      if (!/^(\+968)?[79]\d{7}$/.test(v.replace(/\s/g, ""))) return "Enter an 8-digit Omani number starting with 7 or 9.";
      return "";
    },
    subject: function (v) {
      return v === "" ? "Please choose a subject." : "";
    },
    message: function (v) {
      if (v === "") return "Please write a message.";
      if (v.length < 20) return "Message must be at least 20 characters (" + v.length + "/20).";
      return "";
    }
  };

  function validateField(key) {
    const input = fields[key];
    const error = rules[key](input.value.trim());
    const group = input.closest(".form-group");
    document.getElementById(key + "Error").textContent = error;
    group.classList.toggle("invalid", error !== "");
    group.classList.toggle("valid", error === "" && input.value.trim() !== "");
    input.setAttribute("aria-invalid", error !== "");
    return error === "";
  }

  Object.keys(fields).forEach(function (key) {
    fields[key].addEventListener("blur", function () { validateField(key); });
    fields[key].addEventListener("input", function () {
      if (fields[key].closest(".form-group").classList.contains("invalid")) validateField(key);
    });
  });

  fields.message.addEventListener("input", function () {
    charCount.textContent = fields.message.value.length + " / 500";
  });

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    success.hidden = true;

    let allValid = true;
    let firstInvalid = null;
    Object.keys(fields).forEach(function (key) {
      if (!validateField(key)) {
        allValid = false;
        if (!firstInvalid) firstInvalid = fields[key];
      }
    });

    if (!allValid) {
      firstInvalid.focus();
      showToast("Please fix the highlighted fields");
      return;
    }

    const firstName = fields.name.value.trim().split(" ")[0];
    success.textContent = "Thank you, " + firstName + "! Your message has been sent. We will reply to " +
      fields.email.value.trim() + " within one hour.";
    success.hidden = false;
    form.reset();
    charCount.textContent = "0 / 500";
    form.querySelectorAll(".form-group").forEach(function (g) { g.classList.remove("valid", "invalid"); });
  });
}

/* ---------- 5a. Testimonials slider ---------- */
function initTestimonials() {
  const slider = document.getElementById("testimonials");
  if (!slider) return;

  const slides = slider.querySelectorAll(".testimonial");
  const dotsBox = document.getElementById("sliderDots");
  let index = 0;
  let timer;

  slides.forEach(function (_, i) {
    const dot = document.createElement("button");
    dot.setAttribute("aria-label", "Show testimonial " + (i + 1));
    dot.addEventListener("click", function () { show(i); restart(); });
    dotsBox.appendChild(dot);
  });
  const dots = dotsBox.querySelectorAll("button");

  function show(i) {
    slides[index].classList.remove("active");
    dots[index].classList.remove("active");
    index = i;
    slides[index].classList.add("active");
    dots[index].classList.add("active");
  }
  function restart() {
    clearInterval(timer);
    timer = setInterval(function () { show((index + 1) % slides.length); }, 5000);
  }

  dots[0].classList.add("active");
  restart();
}

/* ---------- 5b. FAQ accordion ---------- */
function initAccordion() {
  document.querySelectorAll(".accordion-header").forEach(function (header) {
    header.addEventListener("click", function () {
      const panel = header.nextElementSibling;
      const isOpen = header.getAttribute("aria-expanded") === "true";
      header.setAttribute("aria-expanded", !isOpen);
      panel.style.maxHeight = isOpen ? null : panel.scrollHeight + "px";
    });
  });
}

/* ---------- 5c. Animated counters (About page) ---------- */
function initCounters() {
  const counters = document.querySelectorAll(".stat-number");
  if (!counters.length) return;

  function animate(el) {
    const target = parseInt(el.dataset.target, 10);
    const duration = 1500;
    const start = performance.now();
    function step(now) {
      const progress = Math.min((now - start) / duration, 1);
      el.textContent = Math.floor(progress * target).toLocaleString() + (progress === 1 ? "+" : "");
      if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animate(entry.target);
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.5 });
    counters.forEach(function (c) { observer.observe(c); });
  } else {
    counters.forEach(animate);
  }
}

/* ---------- 6a. Open / closed status (Oman time, UTC+4) ---------- */
function initOpenStatus() {
  const badge = document.getElementById("openStatus");
  const now = new Date();
  const omanTime = new Date(now.getTime() + now.getTimezoneOffset() * 60000 + 4 * 3600000);
  const day = omanTime.getDay(); // 5 = Friday
  const hour = omanTime.getHours();
  const openHour = day === 5 ? 14 : 6;
  const isOpen = hour >= openHour && hour < 22;

  badge.textContent = isOpen ? "● Open now" : "● Closed now";
  badge.classList.add(isOpen ? "open" : "closed");
}

/* ---------- 6b. Back-to-top button ---------- */
function initBackToTop() {
  const btn = document.getElementById("backToTop");
  window.addEventListener("scroll", function () {
    btn.classList.toggle("show", window.scrollY > 400);
  });
  btn.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
}
