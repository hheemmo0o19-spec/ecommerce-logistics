# Setup and Installation Guide

## Prerequisites

- Python 3.8 or higher
- MongoDB 4.0 or higher
- pip (Python package manager)
- Git

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/hheemmo0o19-spec/ecommerce-logistics.git
cd ecommerce-logistics
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:
- **Linux/Mac**: `source venv/bin/activate`
- **Windows**: `venv\Scripts\activate`

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and update:
- `SECRET_KEY` - Set a secure key
- `MONGODB_URI` - MongoDB connection string
- `MONGODB_DATABASE` - Database name
- Other API keys as needed

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 7. Run Development Server

```bash
python manage.py runserver
```

Access the application:
- Main site: http://localhost:8000/
- Admin panel: http://localhost:8000/admin/
- API: http://localhost:8000/api/

## MongoDB Setup

### Local MongoDB

1. Download and install MongoDB from https://www.mongodb.com/try/download/community
2. Start MongoDB service
3. Update `.env` with your MongoDB URI

### Cloud MongoDB (MongoDB Atlas)

1. Create account at https://www.mongodb.com/cloud/atlas
2. Create a cluster
3. Get connection string
4. Update `.env`:
   ```
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
   MONGODB_DATABASE=ecommerce_logistics
   ```

## Running Tests

```bash
python manage.py test
```

## Loading Sample Data

```bash
python manage.py loaddata sample_data.json
```

## Deployment

### Using Docker

1. Build image:
   ```bash
   docker build -t ecommerce-logistics .
   ```

2. Run container:
   ```bash
   docker run -p 8000:8000 ecommerce-logistics
   ```

### Using Heroku

1. Install Heroku CLI
2. Login: `heroku login`
3. Create app: `heroku create your-app-name`
4. Push code: `git push heroku main`

### Using AWS

See `docs/AWS_DEPLOYMENT.md` for detailed instructions.

## Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB is running
- Check `MONGODB_URI` in `.env`
- Verify network connectivity

### Port 8000 Already in Use
```bash
python manage.py runserver 8001
```

### Dependencies Issues
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## Support

For issues, please open a GitHub issue or contact the development team.
