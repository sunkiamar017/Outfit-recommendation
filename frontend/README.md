# Outfit Recommendation Frontend

This is the React frontend for the Outfit Recommendation System. It provides a user-friendly interface for users to input their preferences and receive personalized outfit recommendations.

## Features

- **User Input Form**: Collect height, weight, gender, occasion, color preferences, and outfit type
- **Image Upload**: Optional photo upload for skin tone analysis
- **Recommendation Display**: Shows personalized outfit recommendations with scores
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Modern UI**: Clean, gradient-based design with smooth animations

## Prerequisites

- Node.js (version 14 or higher)
- npm or yarn

## Installation

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

## Running the Application

1. Make sure the backend API is running on `http://localhost:8000`
   - Navigate to the `app` directory
   - Run: `python main.py`

2. Start the React development server:
   ```bash
   npm start
   ```

3. Open your browser and navigate to `http://localhost:3000`

## Project Structure

```
frontend/
├── public/
│   ├── index.html
│   └── ...
├── src/
│   ├── App.tsx          # Main application component
│   ├── App.css          # Application styles
│   ├── index.tsx        # Application entry point
│   └── ...
├── package.json         # Dependencies and scripts
└── README.md           # This file
```

## API Integration

The frontend communicates with the backend API through the following endpoint:

- `POST /recommend_outfit` - Submit user preferences and receive outfit recommendations

The API request includes:
- Height and weight measurements
- Gender selection
- Occasion type
- Optional color preference
- Optional outfit type
- Optional image for skin tone analysis

## Key Components

### App.tsx
The main application component that handles:
- Form state management
- API communication
- Recommendation display
- Error handling

### App.css
Comprehensive styling including:
- Responsive grid layouts
- Modern gradient designs
- Card-based recommendation display
- Mobile-first responsive design

## Development

### Available Scripts

- `npm start` - Runs the app in development mode
- `npm test` - Launches the test runner
- `npm run build` - Builds the app for production
- `npm run eject` - Ejects from Create React App (one-way operation)

### Proxy Configuration

The app includes a proxy configuration in `package.json` to forward API requests to the backend server, avoiding CORS issues during development.

## Browser Compatibility

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### Common Issues

1. **CORS Errors**: Make sure the backend is running on port 8000
2. **API Connection**: Verify the backend server is accessible
3. **Build Errors**: Run `npm install` to ensure all dependencies are installed

### Development Tips

- The app uses TypeScript for type safety
- Axios is used for HTTP requests
- The design is responsive and mobile-friendly
- All form inputs include validation

## Production Deployment

For production deployment:

1. Build the application:
   ```bash
   npm run build
   ```

2. Deploy the `build` folder to your web server
3. Ensure the backend API is accessible from your deployment environment

## Contributing

When making changes:
- Follow the existing code style
- Test on different screen sizes
- Verify API integration works correctly
- Update this README if adding new features
