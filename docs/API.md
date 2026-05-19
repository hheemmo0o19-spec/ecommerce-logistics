# API Documentation

## Base URL

```
http://localhost:8000/api
```

## Authentication

API requests require token authentication:

```
Authorization: Token YOUR_TOKEN_HERE
```

## Orders API

### List Orders

```
GET /orders/
```

Query Parameters:
- `status`: Filter by status (pending, processing, shipped, delivered, cancelled)
- `email`: Filter by customer email
- `page`: Page number (default: 1)
- `page_size`: Items per page (default: 20)

**Response:**
```json
{
  "count": 100,
  "next": "http://api/orders/?page=2",
  "results": [
    {
      "id": 1,
      "order_id": "ORD-001",
      "customer_name": "John Doe",
      "customer_email": "john@example.com",
      "status": "in_transit",
      "total_amount": "150.00",
      "created_at": "2026-05-19T10:30:00Z",
      "items": [...],
      "status_history": [...]
    }
  ]
}
```

### Create Order

```
POST /orders/
```

**Request:**
```json
{
  "customer_name": "John Doe",
  "customer_email": "john@example.com",
  "customer_phone": "+1234567890",
  "delivery_address": "123 Main St, City, Country",
  "total_amount": "150.00",
  "items": [
    {
      "product_name": "Laptop",
      "product_id": "PROD-001",
      "quantity": 1,
      "unit_price": "150.00"
    }
  ]
}
```

### Get Order Details

```
GET /orders/{id}/
```

### Update Order

```
PUT /orders/{id}/
```

### Cancel Order

```
POST /orders/{id}/cancel_order/
```

### Track Order

```
GET /orders/{id}/tracking/
```

## E-commerce API

### List E-commerce Sites

```
GET /ecommerce/sites/
```

### Add E-commerce Site

```
POST /ecommerce/sites/
```

**Request:**
```json
{
  "name": "Amazon",
  "url": "https://amazon.com",
  "api_endpoint": "https://api.amazon.com",
  "api_key": "your-api-key",
  "category": "amazon"
}
```

### Sync Products from Site

```
POST /ecommerce/sites/{id}/sync_products/
```

### List Products

```
GET /ecommerce/products/
```

Query Parameters:
- `site`: Filter by site ID
- `category`: Filter by category
- `search`: Search by product name

## Logistics API

### List Drivers

```
GET /logistics/drivers/
```

### Create Shipment

```
POST /logistics/shipments/
```

**Request:**
```json
{
  "order": 1,
  "driver": 1,
  "origin_address": "Warehouse Address",
  "destination_address": "Customer Address",
  "estimated_delivery": "2026-05-24T18:00:00Z"
}
```

### Track Shipment

```
GET /logistics/shipments/{id}/track/
```

**Response:**
```json
{
  "tracking_number": "TRACK-001",
  "status": "in_transit",
  "current_location": {
    "latitude": 24.4539,
    "longitude": 54.3773
  },
  "estimated_delivery": "2026-05-24T18:00:00Z",
  "tracking_history": [...]
}
```

### Update Delivery Attempt

```
POST /logistics/delivery-attempts/
```

## Inventory API

### List Warehouses

```
GET /inventory/warehouses/
```

### Get Inventory

```
GET /inventory/inventory/
```

Query Parameters:
- `warehouse`: Filter by warehouse ID
- `product`: Filter by product ID

### Low Stock Items

```
GET /inventory/inventory/low_stock/
```

### Adjust Inventory

```
POST /inventory/inventory/{id}/adjust/
```

**Request:**
```json
{
  "quantity": 10,
  "reason": "Restock from supplier"
}
```

### Stock Alerts

```
GET /inventory/alerts/
```

## Error Handling

API returns standard HTTP status codes:

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `500` - Server Error

**Error Response:**
```json
{
  "error": "Error message",
  "details": "Additional error information"
}
```

## Rate Limiting

API has rate limiting of 1000 requests per hour per IP.

## Pagination

List endpoints support pagination:

```
GET /orders/?page=2&page_size=50
```

## Filtering

Use filter parameters:

```
GET /orders/?status=delivered&email=john@example.com
```

## Sorting

Use `-` prefix for descending order:

```
GET /orders/?ordering=-created_at
```
