# 🌾 Smart Crop Advisory System

A machine learning-based web application that recommends suitable crops based on soil and environmental conditions, helping farmers make informed decisions for better yield and sustainability.

🔗 **Live Demo:** [smart-crop-advisory-system-w4a5.onrender.com](https://smart-crop-advisory-system-w4a5.onrender.com)

## 📌 Features

- Predicts the most suitable crop based on input parameters (soil nutrients, temperature, humidity, rainfall, pH, etc.)
- Trained machine learning model for accurate crop recommendations
- Simple, user-friendly web interface to enter conditions and get instant results
- Ready for deployment (includes a Procfile for platforms like Heroku/Render)

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Machine Learning:** scikit-learn
- **Frontend:** HTML, CSS (via `templates/` and `static/`)
- **Model:** Pre-trained model (`crop_model.pkl`)

## 📂 Project Structure

```
smart-crop-advisory-system/
│
├── dataset/            # Dataset used for training the model
├── static/              # CSS, JS, and static assets
├── templates/           # HTML templates for the web app
├── app.py               # Main Flask application
├── train_model.py       # Script to train the ML model
├── crop_model.pkl        # Saved trained model
├── requirements.txt      # Python dependencies
├── Procfile              # For deployment
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed
- pip package manager

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/mpranathi19/smart-crop-advisory-system.git
   cd smart-crop-advisory-system
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application
   ```bash
   python app.py
   ```

4. Open your browser and go to:
   ```
   http://127.0.0.1:5000
   ```

### (Optional) Retrain the Model

If you'd like to retrain the model with updated data:
```bash
python train_model.py
```

## 📊 Dataset

The model is trained on crop and soil condition data available in the `dataset/` folder.

## 🌱 Future Improvements

- Add fertilizer recommendation based on soil type
- Integrate weather API for real-time environmental data
- Improve UI/UX with better visualizations

## 👩‍💻 Author

**Pranathi M**
GitHub: [mpranathi19](https://github.com/mpranathi19)

## 📄 License

This project is open source and available for educational use.
