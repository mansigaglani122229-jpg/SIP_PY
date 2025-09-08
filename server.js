const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
const app = express();

// Enable CORS for all routes with more specific configuration
app.use(cors({
    origin: ['http://localhost:3000', 'http://127.0.0.1:3000', 'http://localhost:5500', 'http://127.0.0.1:5500'],
    methods: ['GET', 'POST', 'OPTIONS'],
    allowedHeaders: ['Content-Type', 'Accept'],
    credentials: true
}));

// Parse JSON bodies with increased limit
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: true, limit: '10mb' }));

// MongoDB Connection with retry logic
const connectWithRetry = async () => {
    try {
        await mongoose.connect('mongodb://127.0.0.1:27017/pawsome_pets', {
            useNewUrlParser: true,
            useUnifiedTopology: true,
            serverSelectionTimeoutMS: 5000
        });
        console.log('Connected to MongoDB successfully');
    } catch (error) {
        console.error('MongoDB connection error:', error);
        console.log('Retrying connection in 5 seconds...');
        setTimeout(connectWithRetry, 5000);
    }
};

connectWithRetry();

// Purchase Schema
const purchaseSchema = new mongoose.Schema({
    customer_name: String,
    email: String,
    phone: String,
    items: [{
        type: String,
        item_id: String,
        name: String,
        price: Number,
        quantity: Number
    }],
    total_amount: Number,
    purchase_date: Date
});

const Purchase = mongoose.model('Purchase', purchaseSchema);

// Health check route
app.get('/api/health', (req, res) => {
    res.json({ 
        status: 'ok',
        timestamp: new Date(),
        mongodb: mongoose.connection.readyState === 1 ? 'connected' : 'disconnected'
    });
});

// Test route
app.get('/api/test', (req, res) => {
    res.json({ 
        message: 'Backend server is running!',
        timestamp: new Date()
    });
});

// Purchase route with better error handling
app.post('/api/purchases', async (req, res) => {
    try {
        console.log('Received purchase request:', {
            headers: req.headers,
            body: req.body
        });

        if (!req.body || !req.body.customer_name) {
            throw new Error('Invalid purchase data received');
        }

        const purchaseData = {
            ...req.body,
            purchase_date: new Date()
        };
        
        const purchase = new Purchase(purchaseData);
        await purchase.save();
        
        console.log('Purchase saved successfully:', {
            id: purchase._id,
            customer: purchase.customer_name,
            total: purchase.total_amount
        });

        res.json({
            success: true,
            message: 'Purchase recorded successfully',
            purchase_id: purchase._id,
            total_amount: purchase.total_amount
        });
    } catch (error) {
        console.error('Error saving purchase:', error);
        res.status(500).json({
            success: false,
            error: 'Failed to record purchase: ' + error.message,
            details: error.stack
        });
    }
});

// Error handling middleware
app.use((err, req, res, next) => {
    console.error('Global error handler:', err);
    res.status(500).json({
        success: false,
        error: 'Server error occurred',
        message: err.message,
        stack: process.env.NODE_ENV === 'development' ? err.stack : undefined
    });
});

// Start server with error handling
const PORT = process.env.PORT || 5000;
const server = app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
    console.log(`Health check available at: http://localhost:${PORT}/api/health`);
});

// Handle server errors
server.on('error', (error) => {
    console.error('Server error:', error);
    if (error.code === 'EADDRINUSE') {
        console.error(`Port ${PORT} is already in use. Please try a different port.`);
    }
}); 