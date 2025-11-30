# Fuel Route Optimization API

A Django REST API that calculates optimal fuel stops along US routes based on cost efficiency, vehicle range, and fuel prices.

## 🚀 Features

- **Cost Optimization**: Automatically selects the cheapest fuel stations along the route
- **Range Awareness**: Considers 500-mile vehicle range with 10 MPG fuel efficiency
- **Real Data Integration**: Uses actual fuel prices from CSV database and Mapbox for routing
- **Fast Performance**: Minimal external API calls with quick response times
- **RESTful Design**: Clean Django REST Framework implementation

## 📋 Requirements

- Python 3.8+
- Django 4.2.7
- Django REST Framework
- Mapbox API account (free tier)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd fuel_route
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Mapbox API**
   - Sign up at https://www.mapbox.com/
   - Get your free access token
   - Replace in `route_api/utils.py`:
     ```python
     self.access_token = 'pk.your_actual_token_here'
     ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Start development server**
   ```bash
   python manage.py runserver
   ```

## 🎯 API Usage

**Endpoint:** `POST /api/route/`

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
    "start_location": "New York, NY",
    "finish_location": "Los Angeles, CA"
}
```

**Example Response:**
```json
{
    "total_distance": 2794.3,
    "total_fuel_cost": 699.0,
    "fuel_stops": [
        {
            "station_name": "Costco Gas",
            "address": "123 Broadway New York",
            "latitude": 40.7128,
            "longitude": -74.006,
            "fuel_price": 3.45,
            "fuel_required": 30.0,
            "cost": 103.5,
            "stop_number": 1,
            "distance_from_start": 0.0
        }
    ],
    "vehicle_info": {
        "max_range_miles": 500,
        "mpg": 10,
        "fuel_capacity_gallons": 50
    },
    "route_summary": {
        "start": "40.7127, -74.006",
        "end": "34.0481, -118.2542",
        "fuel_stops_count": 6
    }
}
```

## 📁 Project Structure

```
fuel_route/
├── fuel_route/                 # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── route_api/                  # Main application
│   ├── views.py               # API endpoints and logic
│   ├── utils.py               # Mapbox client and route utilities
│   ├── serializers.py         # Request/response validation
│   ├── urls.py                # API routes
│   └── models.py              # Data models
├── fuel_prices.csv            # Fuel station database
├── requirements.txt           # Python dependencies
└── manage.py                 # Django management script
```

## 🧠 Algorithm

The fuel stop optimization works by:

1. **Route Calculation**: Uses Mapbox API to get route distance and coordinates
2. **Range Analysis**: Determines fuel stops needed based on 500-mile range
3. **Cost Optimization**: For each stop location, finds the cheapest station within 100 miles
4. **Fuel Calculation**: Computes required fuel and total cost based on 10 MPG efficiency

## 🧪 Testing

Test the API with these sample routes:

**Long Route (Multiple Stops):**
```json
{
    "start_location": "New York, NY",
    "finish_location": "Los Angeles, CA"
}
```

**Medium Route (Few Stops):**
```json
{
    "start_location": "Chicago, IL",
    "finish_location": "Denver, CO"
}
```

**Short Route (No Stops):**
```json
{
    "start_location": "Los Angeles, CA",
    "finish_location": "San Francisco, CA"
}
```

## 🎥 Demo Video

[Watch the full demo](https://www.loom.com/share/89d991ce20c24989902ada7c70a58726)

The demo showcases:
- Cost optimization in action
- Multiple route scenarios
- Real-time fuel stop calculations
- Code structure overview

## 🔧 Configuration

### Environment Variables
No environment variables required. Simply update the Mapbox token in `route_api/utils.py`.

### Fuel Station Data
Add more stations to `fuel_prices.csv` with format:
```csv
name,address,lat,lng,price
Costco Gas,123 Main St,34.0522,-118.2437,3.45
```

## 🚀 Deployment

For production deployment:

1. Set `DEBUG = False` in `settings.py`
2. Configure allowed hosts
3. Set up proper database (PostgreSQL recommended)
4. Use production WSGI server (Gunicorn + Nginx)

## 📊 Performance

- **Response Time**: < 2 seconds for most routes
- **API Calls**: 1 route call + 2 geocoding calls per request
- **Cache Ready**: Easy to implement Redis caching for frequent routes

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

## 📄 License

This project is created as part of a coding assessment.

## 👨‍💻 Author

**Ridhesh**  
Django Developer Assignment Submission