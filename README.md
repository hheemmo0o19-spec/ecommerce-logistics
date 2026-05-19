# E-Commerce Logistics Platform

A comprehensive logistics and e-commerce platform for managing goods delivery from the Gulf to Chad, integrating multiple online shopping sites with order management, delivery tracking, and inventory management.

## 🎯 Features

- 📦 **Order Management System** - Create, track, and manage orders
- 🛍️ **E-commerce Integration** - Connect multiple shopping sites
- 🚚 **Delivery/Logistics Tracking** - Real-time delivery status tracking with GPS
- 📊 **Inventory Management** - Track stock levels across locations
- 📱 **Real-time Notifications** - Customer updates on order status
- 🗺️ **Route Optimization** - Efficient delivery routes
- 📈 **Analytics Dashboard** - Performance metrics and insights

## 🛠️ Tech Stack

- **Backend**: Python/Django
- **Frontend**: HTML/CSS
- **Database**: MongoDB
- **API**: Django REST Framework

## 📂 Project Structure

```
ecommerce-logistics/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── orders/
│   ├── ecommerce/
│   ├── logistics/
│   └── inventory/
├── templates/
├── static/
└── docs/
```

## 🚀 Quick Start

1. Clone repository
2. Create virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Configure .env file
5. Run migrations
6. Start server: `python manage.py runserver`

## 📡 API Endpoints

- `GET /api/orders/` - List orders
- `POST /api/orders/` - Create order
- `GET /api/ecommerce/products/` - List products
- `GET /api/logistics/track/<id>/` - Track shipment
- `GET /api/inventory/` - Check inventory

## 📖 Documentation

See `docs/` folder for detailed documentation.

## 📝 License

MIT License
