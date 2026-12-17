# 21. Machine Learning

## Concepts

- Data cleaning and feature engineering
- Training and testing sets
- Supervised and unsupervised learning
- Regression, decision trees, random forests
- K-means and neural networks
- Model evaluation and cross-validation
- Overfitting and underfitting
- Scikit-learn pipelines
- TensorFlow and PyTorch fundamentals

## Example

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit([[1], [2], [3]], [10, 20, 30])
print(model.predict([[4]]))
```

## Practice

- Advertising sales prediction
- Spam detection
- Image classification
- Review sentiment
