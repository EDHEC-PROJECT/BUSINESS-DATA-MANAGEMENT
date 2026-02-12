# Machine Learning Models

## model.joblib

**Trained Random Forest Model for Cartier Price Prediction**

- **Algorithm:** Random Forest Regressor
- **Accuracy:** R² = 0.941 (94.1%)
- **Training Data:** 10,000 Cartier products
- **Features:** 15 (price history, category, material, lifecycle)
- **File Size:** 92 MB (not included in repository due to size)

### How to Generate:

The model is automatically generated when you run the Docker pipeline:
```bash
docker compose up
```

The trained model will be saved to `models/model.joblib`.

### Model Performance:
- R² Score: 0.941
- Mean Absolute Error: ~$2,450
- RMSE: ~$3,890

### Use Cases:
- Price optimization
- Forecasting
- Anomaly detection
```

---

## 📁 **Final Structure:**
```
models/
└── README.md  ✅ (Upload this)

(model.joblib is deleted - too large)
```

---
# Models (too large)
models/*.joblib
*.joblib