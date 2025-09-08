// Sample pets data
const samplePets = [
    {
        _id: 'pet1',
        name: 'Golden Retriever Puppy',
        description: 'Friendly and intelligent 8-week-old Golden Retriever puppy. Great with families and other pets.',
        price: 25000,
        image: 'https://images.unsplash.com/photo-1552053831-71594a27632d?w=500',
        category: 'Dogs'
    },
    {
        _id: 'pet2',
        name: 'Persian Kitten',
        description: 'Beautiful 3-month-old Persian kitten. Calm and affectionate, perfect for apartment living.',
        price: 15000,
        image: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=500',
        category: 'Cats'
    },
    {
        _id: 'pet3',
        name: 'African Grey Parrot',
        description: 'Intelligent and talkative 1-year-old African Grey. Comes with cage and basic supplies.',
        price: 35000,
        image: 'African-grey-parrot.jpg',
        category: 'Birds'
    },
    {
        _id: 'pet4',
        name: 'Betta Fish',
        description: 'Vibrant male Betta fish with beautiful fins. Includes aquarium and care supplies.',
        price: 800,
        image: 'https://images.unsplash.com/photo-1522069169874-c58ec4b76be5?w=500',
        category: 'Fish'
    }
];

// Cart functionality
let cart = JSON.parse(localStorage.getItem('cart')) || [];

// Display products
function displayProducts() {
    const productGrid = document.getElementById('product-grid');
    productGrid.innerHTML = '';

    samplePets.forEach(pet => {
        const productCard = document.createElement('div');
        productCard.className = 'product-card';
        productCard.innerHTML = `
            <img src="${pet.image}" alt="${pet.name}">
            <h3>${pet.name}</h3>
            <p>${pet.description}</p>
            <p class="price">₹${pet.price.toLocaleString('en-IN')}</p>
            <button onclick="addToCart('${pet._id}')" class="add-to-cart">Adopt Now</button>
        `;
        productGrid.appendChild(productCard);
    });
}

// Add to cart functionality
function addToCart(petId) {
    const pet = samplePets.find(p => p._id === petId);
    if (pet) {
        const existingItem = cart.find(item => item._id === petId);
        if (existingItem) {
            existingItem.quantity = (existingItem.quantity || 1) + 1;
        } else {
            cart.push({...pet, quantity: 1});
        }
        localStorage.setItem('cart', JSON.stringify(cart));
        updateCartCount();
        showNotification('Pet added to adoption cart!');
    }
}

// Update cart count
function updateCartCount() {
    const cartCount = document.querySelector('.cart-count');
    const totalItems = cart.reduce((total, item) => total + (item.quantity || 1), 0);
    cartCount.textContent = totalItems;
}

// Show notification
function showNotification(message) {
    const notification = document.createElement('div');
    notification.className = 'notification';
    notification.textContent = message;
    document.body.appendChild(notification);

    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Newsletter form submission
document.getElementById('newsletter-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const email = this.querySelector('input[type="email"]').value;
    showNotification('Thank you for subscribing!');
    this.reset();
});

// Smooth scrolling for navigation links and Shop Now button
function scrollToFeaturedPets() {
    const featuredSection = document.getElementById('featured-products');
    if (featuredSection) {
        featuredSection.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const targetId = this.getAttribute('href').substring(1);
        const target = document.getElementById(targetId);
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add CSS for product cards, notifications, and smooth scrolling
const style = document.createElement('style');
style.textContent = `
    .product-card {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }

    .product-card:hover {
        transform: translateY(-5px);
    }

    .product-card img {
        width: 100%;
        height: 200px;
        object-fit: cover;
        border-radius: 5px;
    }

    .product-card h3 {
        margin: 1rem 0;
        color: #333;
        font-size: 1.1rem;
        line-height: 1.4;
    }

    .product-card p {
        color: #666;
        font-size: 0.9rem;
        margin-bottom: 1rem;
    }

    .product-card .price {
        font-size: 1.2rem;
        color: #ff6b6b;
        font-weight: bold;
        margin: 0.5rem 0;
    }

    .add-to-cart {
        width: 100%;
        padding: 0.8rem;
        background-color: #ff6b6b;
        color: white;
        border: none;
        border-radius: 5px;
        cursor: pointer;
        transition: background-color 0.3s ease;
    }

    .add-to-cart:hover {
        background-color: #ff5252;
    }

    .notification {
        position: fixed;
        bottom: 20px;
        right: 20px;
        background-color: #333;
        color: white;
        padding: 1rem 2rem;
        border-radius: 5px;
        animation: slideIn 0.5s ease-out;
    }

    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    html {
        scroll-behavior: smooth;
    }

    .cta-button {
        cursor: pointer;
        transition: transform 0.3s ease;
    }

    .cta-button:hover {
        transform: scale(1.05);
    }
`;
document.head.appendChild(style);

// Initialize the page
document.addEventListener('DOMContentLoaded', () => {
    displayProducts();
    updateCartCount();
}); 