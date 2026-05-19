# System Architecture

## Overview

The E-Commerce Logistics Platform is built using a modular architecture with Django and MongoDB.

```
┌─────────────────────────────────────────────────┐
│              Client Layer                       │
│        (HTML/CSS, Mobile Apps, etc.)           │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│        API Layer (Django REST)                  │
│  - Orders, E-commerce, Logistics, Inventory    │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│      Business Logic Layer (Django Apps)        │
│  - Orders, E-commerce, Logistics, Inventory    │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│        Data Layer (MongoDB)                     │
│  - Collections, Indexes, Validation            │
└─────────────────────────────────────────────────┘
```

## Core Modules

### 1. Orders Module

**Responsibility**: Order management and tracking

**Models**:
- `Order` - Main order entity
- `OrderItem` - Individual items in order
- `OrderStatusHistory` - Audit trail of status changes

**Features**:
- Create and manage orders
- Track order status
- Cancel orders
- View order history

### 2. E-commerce Module

**Responsibility**: Integration with multiple shopping platforms

**Models**:
- `EcommerceSite` - Third-party shopping sites
- `Product` - Unified product catalog
- `ProductSyncLog` - History of product synchronization

**Features**:
- Connect to multiple e-commerce platforms
- Sync products and inventory
- Unified product search
- Price comparison

### 3. Logistics Module

**Responsibility**: Delivery and shipment tracking

**Models**:
- `Driver` - Delivery personnel
- `Shipment` - Shipment tracking
- `ShipmentTracking` - GPS tracking history
- `DeliveryAttempt` - Delivery attempts and proofs

**Features**:
- Create shipments
- Real-time GPS tracking
- Driver management
- Delivery proof collection
- Route optimization

### 4. Inventory Module

**Responsibility**: Stock management across locations

**Models**:
- `Warehouse` - Physical storage locations
- `Inventory` - Stock levels per product per location
- `InventoryLog` - Audit trail of inventory changes
- `StockAlert` - Low stock and overstock alerts

**Features**:
- Multi-warehouse inventory
- Stock level tracking
- Reorder management
- Low stock alerts
- Inventory history

## Data Flow

### Order Creation Flow

```
1. Customer Places Order
   ↓
2. Order created in Orders module
   ↓
3. Inventory reserved from warehouses
   ↓
4. Shipment created in Logistics module
   ↓
5. Driver assigned
   ↓
6. GPS tracking begins
   ↓
7. Order delivered
   ↓
8. Inventory updated (actual removal)
   ↓
9. Order marked complete
```

### E-commerce Sync Flow

```
1. Sync initiated for shopping site
   ↓
2. Fetch products from API
   ↓
3. Parse and validate data
   ↓
4. Update Product collection
   ↓
5. Sync inventory across all sites
   ↓
6. Log sync results
   ↓
7. Alert on sync failures
```

## Database Design

### Collections

#### Orders
```javascript
{
  _id: ObjectId,
  order_id: String,
  customer_name: String,
  customer_email: String,
  status: String,
  items: Array,
  total_amount: Decimal,
  created_at: Date,
  updated_at: Date
}
```

#### Products
```javascript
{
  _id: ObjectId,
  site_id: ObjectId,
  site_product_id: String,
  name: String,
  price: Decimal,
  image_url: String,
  is_available: Boolean,
  last_updated: Date
}
```

#### Shipments
```javascript
{
  _id: ObjectId,
  order_id: ObjectId,
  driver_id: ObjectId,
  tracking_number: String,
  status: String,
  current_location: {
    latitude: Float,
    longitude: Float
  },
  estimated_delivery: Date,
  actual_delivery: Date
}
```

#### Inventory
```javascript
{
  _id: ObjectId,
  product_id: ObjectId,
  warehouse_id: ObjectId,
  quantity_on_hand: Integer,
  quantity_reserved: Integer,
  reorder_point: Integer,
  last_updated: Date
}
```

## API Endpoints Structure

```
/api/
├── orders/
│   ├── GET    List orders
│   ├── POST   Create order
│   ├── {id}/
│   │   ├── GET    Get order
│   │   ├── PUT    Update order
│   │   ├── DELETE Cancel order
│   │   ├── tracking/    Get tracking info
│   │   └── cancel_order/  Cancel order
│   └── items/
│       └── CRUD operations
├── ecommerce/
│   ├── sites/
│   │   ├── GET    List sites
│   │   ├── POST   Add site
│   │   └── {id}/sync_products/  Sync
│   ├── products/
│   │   └── GET    List products
│   └── sync-logs/
│       └── GET    View sync history
├── logistics/
│   ├── drivers/        Driver management
│   ├── shipments/      Shipment CRUD
│   ├── tracking/       Tracking history
│   └── delivery-attempts/  Delivery records
└── inventory/
    ├── warehouses/     Warehouse management
    ├── inventory/      Stock management
    ├── logs/           Inventory history
    └── alerts/         Stock alerts
```

## Security Considerations

1. **Authentication**: Token-based API authentication
2. **Authorization**: Role-based access control
3. **Data Validation**: Input sanitization and validation
4. **Encryption**: SSL/TLS for data in transit
5. **Rate Limiting**: Prevent API abuse
6. **CORS**: Configured for allowed origins

## Scalability

### Horizontal Scaling
- Stateless API servers
- Load balancer for API distribution
- MongoDB replication sets

### Vertical Scaling
- Database indexing optimization
- API caching (Redis)
- Asynchronous tasks (Celery)

## Performance Optimization

1. **Database Indexes**: Created on frequently queried fields
2. **Pagination**: Limit large result sets
3. **Caching**: Redis for frequently accessed data
4. **Async Tasks**: Celery for heavy operations
5. **API Optimization**: Minimal data transfer

## Deployment Architecture

```
┌─────────────────────────────────────────┐
│         Load Balancer                   │
│    (Nginx, AWS ELB, etc.)              │
└────────────┬────────────────────────────┘
             │
    ┌────────┼────────┐
    ▼        ▼        ▼
┌───────┬────────┬──────────┐
│ API   │ API    │ API      │
│ Server│ Server │ Server   │
└───┬───┴───┬────┴──┬───────┘
    │       │       │
    └───────┼───────┘
            ▼
    ┌───────────────────┐
    │  MongoDB Cluster  │
    │  (Primary/Slave)  │
    └───────────────────┘
            │
    ┌───────┴────────┐
    ▼                ▼
┌─────────┐    ┌──────────┐
│Redis    │    │Backup    │
│Cache    │    │Server    │
└─────────┘    └──────────┘
```
