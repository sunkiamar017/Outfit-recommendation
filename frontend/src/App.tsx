import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

// Configure axios to use the deployed backend URL
const API_BASE_URL = 'https://outfit-recommendation-ild7.onrender.com';
axios.defaults.baseURL = API_BASE_URL;

interface OutfitItem {
  product_id: number;
  product_name: string;
  baseColour: string;
  category: string;
}

interface CompleteOutfit {
  outfit_id: number;
  score: number;
  topwear: OutfitItem | null;
  bottomwear: OutfitItem | null;
  footwear: OutfitItem | null;
  description: string;
}

const App: React.FC = () => {
  const [formData, setFormData] = useState({
    height: '',
    weight: '',
    gender: 'male',
    occasion: 'casual',
    color_preference: '',
    outfit_type: ''
  });
  const [selectedImage, setSelectedImage] = useState<File | null>(null);
  const [recommendations, setRecommendations] = useState<CompleteOutfit[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string>('');

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleImageChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setSelectedImage(e.target.files[0]);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const requestData = {
        height: parseInt(formData.height),
        weight: parseInt(formData.weight),
        gender: formData.gender,
        occasion: formData.occasion,
        color_preference: formData.color_preference,
        outfit_type: formData.outfit_type
      };

      const response = await axios.post<CompleteOutfit[]>(
        '/recommend_outfit',
        requestData,
        {
          headers: {
            'Content-Type': 'application/json',
          },
        }
      );

      setRecommendations(response.data);
    } catch (err) {
      setError('Failed to get recommendations. Please check your inputs and try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Outfit Recommendation System</h1>
        <p>Get personalized outfit recommendations based on your preferences and skin tone</p>
      </header>

      <main className="main-content">
        <div className="form-container">
          <h2>Tell us about yourself</h2>
          <form onSubmit={handleSubmit} className="recommendation-form">
            <div className="form-row">
              <div className="form-group">
                <label htmlFor="height">Height (cm):</label>
                <input
                  type="number"
                  id="height"
                  name="height"
                  value={formData.height}
                  onChange={handleInputChange}
                  required
                  min="100"
                  max="250"
                />
              </div>
              <div className="form-group">
                <label htmlFor="weight">Weight (kg):</label>
                <input
                  type="number"
                  id="weight"
                  name="weight"
                  value={formData.weight}
                  onChange={handleInputChange}
                  required
                  min="30"
                  max="200"
                />
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label htmlFor="gender">Gender:</label>
                <select
                  id="gender"
                  name="gender"
                  value={formData.gender}
                  onChange={handleInputChange}
                >
                  <option value="male">Male</option>
                  <option value="female">Female</option>
                </select>
              </div>
              <div className="form-group">
                <label htmlFor="occasion">Occasion:</label>
                <select
                  id="occasion"
                  name="occasion"
                  value={formData.occasion}
                  onChange={handleInputChange}
                >
                  <option value="casual">Casual</option>
                  <option value="formal">Formal</option>
                  <option value="party">Party</option>
                  <option value="sports">Sports</option>
                  <option value="ethnic">Ethnic</option>
                </select>
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label htmlFor="color_preference">Color Preference (optional):</label>
                <input
                  type="text"
                  id="color_preference"
                  name="color_preference"
                  value={formData.color_preference}
                  onChange={handleInputChange}
                  placeholder="e.g., blue, red, navy"
                />
              </div>
              <div className="form-group">
                <label htmlFor="outfit_type">Outfit Type (optional):</label>
                <input
                  type="text"
                  id="outfit_type"
                  name="outfit_type"
                  value={formData.outfit_type}
                  onChange={handleInputChange}
                  placeholder="e.g., shirt, dress, jeans"
                />
              </div>
            </div>

            <div className="form-group">
              <label htmlFor="image">Upload Photo for Skin Tone Analysis (optional):</label>
              <input
                type="file"
                id="image"
                name="image"
                onChange={handleImageChange}
                accept="image/*"
              />
              {selectedImage && (
                <p className="selected-file">Selected: {selectedImage.name}</p>
              )}
            </div>

            <button type="submit" disabled={loading} className="submit-btn">
              {loading ? 'Getting Recommendations...' : 'Get Recommendations'}
            </button>
          </form>

          {error && <div className="error-message">{error}</div>}
        </div>

        {recommendations.length > 0 && (
          <div className="recommendations-container">
            <h2>Your Recommended Outfits</h2>
            <div className="recommendations-grid">
              {recommendations.map((outfit, index) => (
                <div key={outfit.outfit_id} className="recommendation-card">
                  <div className="card-header">
                    <span className="rank">Outfit #{outfit.outfit_id}</span>
                    <span className="score">Score: {(outfit.score * 100).toFixed(1)}%</span>
                  </div>
                  <div className="card-content">
                    <h3>Complete Outfit</h3>
                    <p className="outfit-description">{outfit.description}</p>
                    <div className="outfit-items">
                      {outfit.topwear && (
                        <div className="outfit-item">
                          <strong>Topwear:</strong> {outfit.topwear.product_name} ({outfit.topwear.baseColour})
                        </div>
                      )}
                      {outfit.bottomwear && (
                        <div className="outfit-item">
                          <strong>Bottomwear:</strong> {outfit.bottomwear.product_name} ({outfit.bottomwear.baseColour})
                        </div>
                      )}
                      {outfit.footwear && (
                        <div className="outfit-item">
                          <strong>Footwear:</strong> {outfit.footwear.product_name} ({outfit.footwear.baseColour})
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  );
};

export default App;
