# Pawsome Pet Store

A web-based pet store application with product catalog, shopping cart, and purchase functionality.

## Setup Instructions

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure MongoDB is running and accessible with the connection string in app.py

3. Start the Flask server:
```bash
python app.py
```

4. Open the website:
- Open `index.html` in your web browser
- Or use a local server (e.g., Live Server in VS Code)

## Features

- Browse pets and pet products
- Add items to shopping cart
- Complete purchases
- View order history

## File Structure

- `app.py` - Flask backend server
- `index.html` - Main store page
- `cart.html` - Shopping cart page
- `script.js` - Frontend JavaScript
- `styles.css` - CSS styles
- `requirements.txt` - Python dependencies

## API Endpoints

- `GET /api/pets` - Get all pets
- `GET /api/products` - Get all products
- `POST /api/purchases` - Create a new purchase
- `GET /api/purchases` - Get all purchases
- `GET /api/health` - Check server health
- `GET /api/test-purchases` - Test purchases collection

## Troubleshooting

If you encounter any issues:

1. Check if the Flask server is running
2. Verify MongoDB connection
3. Check browser console for errors
4. Check Flask server logs for errors 