# Outfit Recommendation System

A full-stack application that provides personalized outfit recommendations based on user preferences, body measurements, and skin tone analysis.

## 🌟 Features

### Backend (FastAPI + Python)
- **Personalized Recommendations**: Uses collaborative filtering and content-based filtering
- **Skin Tone Analysis**: Analyzes uploaded photos to determine skin tone and recommend complementary colors
- **Multi-factor Scoring**: Considers height, weight, gender, occasion, color preferences, and skin tone
- **RESTful API**: Clean, documented API endpoints
- **Data Processing**: Handles large fashion datasets efficiently with pandas

### Frontend (React + TypeScript)
- **Modern UI**: Clean, responsive design with gradient-based styling
- **User-Friendly Forms**: Intuitive input collection with validation
- **Image Upload**: Support for photo upload for skin tone analysis
- **Real-time Results**: Instant display of personalized recommendations
- **Mobile Responsive**: Works seamlessly on all device sizes

## 🏗️ Architecture

```
┌─────────────────┐    HTTP/REST    ┌─────────────────┐
│   React App     │ ◄──────────────► │   FastAPI       │
│  (Frontend)     │                  │   (Backend)     │
│                 │                  │                 │
│ - User Forms    │                  │ - ML Models     │
│ - Image Upload  │                  │ - Data Processing│
│ - Results Display│                 │ - Skin Analysis │
└─────────────────┘                  └─────────────────┘
                                               │
                                               ▼
                                    ┌─────────────────┐
                                    │   Data Store    │
                                    │                 │
                                    │ - Fashion Data  │
                                    │ - Color Mappings│
                                    │ - Skin Tones    │
                                    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### 1. Clone and Setup
```bash
git clone <repository-url>
cd outfit-recommendation-system
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd app

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the backend server
python main.py
```

The backend will be available at `http://localhost:8000`

### 3. Frontend Setup
```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install

# Start the development server
npm start
```

The frontend will be available at `http://localhost:3000`

### 4. Run Integration Tests
```bash
# From project root (with backend running)
python test_full_integration.py
```

## 📁 Project Structure

```
outfit-recommendation-system/
├── app/                          # Backend Application
│   ├── main.py                   # FastAPI application entry point
│   ├── requirements.txt          # Python dependencies
│   ├── data/                     # Data files
│   │   ├── processed_data.parquet # Fashion dataset
│   │   ├── skin_tone_to_color_mapping.json
│   │   └── skin_tones.json
│   └── venv/                     # Virtual environment
├── frontend/                     # React Frontend
│   ├── src/
│   │   ├── App.tsx              # Main React component
│   │   ├── App.css              # Application styles
│   │   └── index.tsx            # Entry point
│   ├── public/
│   │   └── index.html           # HTML template
│   ├── package.json             # Node.js dependencies
│   └── README.md               # Frontend documentation
├── test_full_integration.py     # Integration test suite
├── API_TESTING_GUIDE.md         # API documentation
└── README.md                   # This file
```

## 🔧 Configuration

### Backend Configuration
- **Port**: 8000 (configurable in `main.py`)
- **Data Files**: Located in `app/data/`
- **Logging**: Configured for development and production

### Frontend Configuration
- **Port**: 3000 (default React port)
- **API Proxy**: Configured to forward requests to backend
- **Environment**: Development and production builds supported

## 🧪 Testing

### Backend Testing
```bash
# Test API endpoints
python test_fix.py

# Test with different scenarios
python test_fix2.py
```

### Frontend Testing
```bash
cd frontend
npm test
```

### Integration Testing
```bash
python test_full_integration.py
```

## 📊 API Endpoints

### GET `/`
Health check endpoint

### POST `/recommend_outfit`
Get personalized outfit recommendations

**Request Parameters:**
- `height` (string): Height in cm
- `weight` (string): Weight in kg  
- `gender` (string): "male" or "female"
- `occasion` (string): "casual", "formal", "party", "sports", "ethnic"
- `color_preference` (string, optional): Preferred color
- `outfit_type` (string, optional): Type of outfit
- `image` (file, optional): Photo for skin tone analysis

**Response:**
```json
[
  {
    "product_id": 12345,
    "product_name": "Men's Blue Casual Shirt",
    "baseColour": "navy blue",
    "usage": "casual",
    "score": 0.85
  }
]
```

## 🎨 Features in Detail

### Recommendation Algorithm
The system uses a hybrid approach:

1. **Content-Based Filtering**: Matches items based on attributes
2. **Collaborative Filtering**: Uses user behavior patterns
3. **Personalization**: Incorporates user measurements and preferences
4. **Skin Tone Analysis**: Recommends complementary colors

### Skin Tone Analysis
- Upload a photo for automatic skin tone detection
- Maps skin tone to complementary color palettes
- Provides personalized color recommendations

### Scoring System
- **Base Score**: Item popularity and rating
- **Personalization Boost**: User preference matching
- **Occasion Matching**: Suitability for specific events
- **Color Compatibility**: Skin tone and preference alignment

## 🔒 Security Considerations

- Input validation on all endpoints
- File upload restrictions
- CORS configuration
- Error handling without information leakage

## 🚀 Deployment

### Backend Deployment
```bash
# Using gunicorn
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

# Using Docker
docker build -t outfit-backend .
docker run -p 8000:8000 outfit-backend
```

### Frontend Deployment
```bash
# Build for production
cd frontend
npm run build

# Deploy build/ directory to web server
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the integration test suite
6. Submit a pull request

## 📝 Development Guidelines

### Backend
- Follow Python PEP 8 style guide
- Use type hints for all functions
- Write comprehensive docstrings
- Add error handling for all edge cases

### Frontend
- Use TypeScript for type safety
- Follow React best practices
- Implement responsive design
- Test on multiple browsers

## 🐛 Troubleshooting

### Common Issues

**Backend won't start:**
- Check Python version (3.8+)
- Verify all dependencies installed
- Check data files exist in `app/data/`

**Frontend build fails:**
- Ensure Node.js 14+ installed
- Clear node_modules and reinstall
- Check for TypeScript errors

**API connection errors:**
- Verify backend is running on port 8000
- Check CORS configuration
- Ensure proxy settings correct

### Getting Help

1. Check the logs for detailed error messages
2. Run the integration test suite
3. Review the API documentation
4. Check the troubleshooting section in frontend README

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Fashion dataset providers
- Open source community
- FastAPI and React teams
- Contributors and testers
