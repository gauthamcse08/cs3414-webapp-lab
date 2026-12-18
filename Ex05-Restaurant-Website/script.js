const MENU_ITEMS = [
    { id: 1, name: "Crispy Pepper Mushroom", category: "starters", price: 220, desc: "Wok-tossed button mushrooms with crushed Tellicherry pepper." },
    { id: 2, name: "Chicken 65 Courtyard", category: "starters", price: 260, desc: "Spiced crispy chicken tempered with curry leaves and green chili." },
    { id: 3, name: "Chettinad Paneer Masala", category: "mains", price: 310, desc: "Roasted spice gravy with soft cottage cheese cubes." },
    { id: 4, name: "Dindigul Dum Biryani", category: "mains", price: 360, desc: "Aromatic seeraga samba rice slow-cooked with saffron and herbs." },
    { id: 5, name: "Malabar Parotta Combo", category: "mains", price: 240, desc: "Flaky layered parottas served with rich salna." },
    { id: 6, name: "Warm Gulab Jamun", category: "desserts", price: 140, desc: "Classic cardamom-syrup dumplings topped with pistachios." },
    { id: 7, name: "Elaneer Payasam", category: "desserts", price: 170, desc: "Chilled tender coconut dessert with roasted cashews." },
    { id: 8, name: "Filter Coffee", category: "drinks", price: 90, desc: "Traditional South Indian degree coffee served frothy and hot." },
    { id: 9, name: "Rose Nannari Cooler", category: "drinks", price: 110, desc: "Refreshing sarsaparilla syrup blended with lime and basil seeds." },
];

const cart = [];
const menuGrid = document.getElementById("menuGrid");
const cartCount = document.getElementById("cartCount");
const cartList = document.getElementById("cartList");
const cartTotal = document.getElementById("cartTotal");

function renderMenu(category = "all") {
    const items = category === "all"
        ? MENU_ITEMS
        : MENU_ITEMS.filter((item) => item.category === category);

    menuGrid.innerHTML = items.map((item) => `
        <article class="dish-card">
            <div>
                <span class="dish-cat">${item.category}</span>
                <h3>${item.name}</h3>
                <p>${item.desc}</p>
            </div>
            <div class="dish-foot">
                <span class="price">&#8377;${item.price}</span>
                <button class="add-btn" data-id="${item.id}">+ Add</button>
            </div>
        </article>
    `).join("");

    menuGrid.querySelectorAll(".add-btn").forEach((btn) => {
        btn.addEventListener("click", () => addToCart(Number(btn.dataset.id)));
    });
}

function addToCart(id) {
    const found = MENU_ITEMS.find((item) => item.id === id);
    if (!found) return;
    cart.push(found);
    updateCart();
}

function updateCart() {
    cartCount.textContent = `Order: ${cart.length}`;
    if (cart.length === 0) {
        cartList.innerHTML = `<li class="muted">No items added yet.</li>`;
        cartTotal.innerHTML = "&#8377;0";
        return;
    }
    const total = cart.reduce((sum, item) => sum + item.price, 0);
    cartList.innerHTML = cart.map((item) => `
        <li><span>${item.name}</span><span>&#8377;${item.price}</span></li>
    `).join("");
    cartTotal.innerHTML = `&#8377;${total}`;
}

document.querySelectorAll(".filter-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
        document.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        renderMenu(btn.dataset.category);
    });
});

document.getElementById("clearCartBtn").addEventListener("click", () => {
    cart.length = 0;
    updateCart();
});

document.getElementById("reserveForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const name = document.getElementById("guestName").value.trim();
    const date = document.getElementById("guestDate").value;
    const time = document.getElementById("guestTime").value;
    const count = document.getElementById("guestCount").value;
    document.getElementById("reserveMessage").textContent =
        `Reservation confirmed for ${name} (${count} guests) on ${date} at ${time}.`;
    e.target.reset();
});

renderMenu();
