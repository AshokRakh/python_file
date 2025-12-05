# Importing Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, classification_report,
                           accuracy_score, mean_absolute_error,
                           mean_squared_error)


df = pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\Hotel Reservation\Hotel Reservations.csv')
#print(df)
df.drop(['Booking_ID'], axis=1, inplace=True)

df['date_of_arrival'] = pd.to_datetime(
    df['arrival_year'].astype(str) + '/' +
    df['arrival_month'].astype(str) + '/' +
    df['arrival_date'].astype(str),
    format='mixed',
    errors='coerce')

df.drop(columns=['arrival_date', 'arrival_month', 'arrival_year'], inplace=True)
df.dropna(inplace=True)
df.reset_index(drop=True, inplace=True)
# print(df)

df['avg_price_per_room'].replace(
    0,
    df['avg_price_per_room'].mean(),
    inplace=True)
#print(df)

df.drop(df[df['no_of_adults'] == 0].index, inplace=True)
#print(df)

cols = ['lead_time', 'avg_price_per_room']
Q1 = df[cols].quantile(0.25)
Q3 = df[cols].quantile(0.75)
IQR = Q3 - Q1

# Remove outliers
df = df[~((df[cols] < (Q1 - 1.5 * IQR)) |
          (df[cols] > (Q3 + 1.5 * IQR))).any(axis=1)]

# Label Encoding
le = LabelEncoder()
cols_to_encode = [
    'type_of_meal_plan',
    'room_type_reserved',
    'market_segment_type',
    'booking_status'
]

for col in cols_to_encode:
    df[col] = le.fit_transform(df[col])

# Feature Scaling
scaler = StandardScaler()
df[['lead_time', 'avg_price_per_room']] = scaler.fit_transform(
    df[['lead_time', 'avg_price_per_room']]
)

# Drop date column (causing issues in model training)
df.drop(columns=['date_of_arrival'], inplace=True)

# Train-Test Split
X = df.drop('booking_status', axis=1)
y = df['booking_status']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model Building

# 1. Decision Tree Classifier
dtree = DecisionTreeClassifier()

# Hyperparameter Tuning
grid_param = {
    'max_depth': [2, 4, 6, 8],
    'min_samples_leaf': [2, 4, 6, 8],
    'min_samples_split': [2, 4, 6, 8],
    'criterion': ['gini', 'entropy'],
    'random_state': [0, 42]
}

grid_search = GridSearchCV(
    estimator=dtree,
    param_grid=grid_param,
    cv=5,
    n_jobs=-1
)
grid_search.fit(X_train, y_train)

# Best parameters
best_dtree_params = grid_search.best_params_

# Train with best parameters
dtree = DecisionTreeClassifier(
    criterion=best_dtree_params['criterion'],
    max_depth=best_dtree_params['max_depth'],
    min_samples_leaf=best_dtree_params['min_samples_leaf'],
    min_samples_split=best_dtree_params['min_samples_split'],
    random_state=best_dtree_params['random_state']
)
dtree.fit(X_train, y_train)

# Predictions
d_pred = dtree.predict(X_test)

# 2. Random Forest Classifier
rfc = RandomForestClassifier()

# Hyperparameter Tuning (using same grid as decision tree for simplicity)
grid_search = GridSearchCV(
    estimator=rfc,
    param_grid=grid_param,
    cv=5,
    n_jobs=-1
)
grid_search.fit(X_train, y_train)

# Best parameters
best_rfc_params = grid_search.best_params_

# Train with best parameters
rfc = RandomForestClassifier(
    criterion=best_rfc_params['criterion'],
    max_depth=best_rfc_params['max_depth'],
    min_samples_leaf=best_rfc_params['min_samples_leaf'],
    min_samples_split=best_rfc_params['min_samples_split'],
    random_state=best_rfc_params['random_state'],
    n_estimators=100
)
rfc.fit(X_train, y_train)

# Predictions
r_pred = rfc.predict(X_test)

# 3. Logistic Regression
logreg = LogisticRegression()

# Hyperparameter Tuning
grid_param = {
    'penalty': ['l1', 'l2', 'elasticnet', 'none'],
    'C': [0.001, 0.01, 0.1, 1, 10, 100, 1000],
    'solver': ['newton-cg', 'lbfgs', 'liblinear', 'sag', 'saga'],
    'random_state': [0, 42]
}

grid_search = GridSearchCV(
    estimator=logreg,
    param_grid=grid_param,
    cv=5,
    n_jobs=-1
)
grid_search.fit(X_train, y_train)

# Best parameters
best_logreg_params = grid_search.best_params_

# Train with best parameters
logreg = LogisticRegression(
    C=best_logreg_params['C'],
    penalty=best_logreg_params['penalty'],
    random_state=best_logreg_params['random_state'],
    solver=best_logreg_params['solver']
)
logreg.fit(X_train, y_train)

# Predictions
l_pred = logreg.predict(X_test)

# Model Evaluation

# 1. Confusion Matrix Heatmap
fig, ax = plt.subplots(1, 3, figsize=(20, 5))

# Decision Tree
sns.heatmap(
    confusion_matrix(y_test, d_pred),
    annot=True,
    cmap='coolwarm',
    ax=ax[0]
).set_title('Decision Tree')

# Random Forest
sns.heatmap(
    confusion_matrix(y_test, r_pred),
    annot=True,
    cmap='coolwarm',
    ax=ax[1]
).set_title('Random Forest')

# Logistic Regression
sns.heatmap(
    confusion_matrix(y_test, l_pred),
    annot=True,
    cmap='coolwarm',
    ax=ax[2]
).set_title('Logistic Regression')

plt.tight_layout()
plt.show()

# 2. Distribution Plot
fig, ax = plt.subplots(1, 3, figsize=(20, 5))

# Decision Tree
sns.distplot(y_test, ax=ax[0], hist=False, label='Actual').set_title('Decision Tree')
sns.distplot(d_pred, ax=ax[0], hist=False, label='Predicted')

# Random Forest
sns.distplot(y_test, ax=ax[1], hist=False, label='Actual').set_title('Random Forest')
sns.distplot(r_pred, ax=ax[1], hist=False, label='Predicted')

# Logistic Regression
sns.distplot(y_test, ax=ax[2], hist=False, label='Actual').set_title('Logistic Regression')
sns.distplot(l_pred, ax=ax[2], hist=False, label='Predicted')

for a in ax:
    a.legend()
plt.tight_layout()
plt.show()

# 3. Classification Report
print('Decision Tree')
print(classification_report(y_test, d_pred))
print('\nRandom Forest')
print(classification_report(y_test, r_pred))
print('\nLogistic Regression')
print(classification_report(y_test, l_pred))

# 4. Model Metrics
models = ['Decision Tree', 'Random Forest', 'Logistic Regression']
predictions = [d_pred, r_pred, l_pred]

metrics_df = pd.DataFrame({
    'Model': models,
    'Accuracy': [accuracy_score(y_test, p) for p in predictions],
    'MAE': [mean_absolute_error(y_test, p) for p in predictions],
    'MSE': [mean_squared_error(y_test, p) for p in predictions]
})

print(metrics_df)

# 5. Model Comparison
fig, ax = plt.subplots(1, 3, figsize=(20, 5))

# Accuracy Score
sns.barplot(
    x='Model',
    y='Accuracy',
    data=metrics_df,
    ax=ax[0]
).set_title('Accuracy Score')

# Mean Absolute Error
sns.barplot(
    x='Model',
    y='MAE',
    data=metrics_df,
    ax=ax[1]
).set_title('Mean Absolute Error')

# Mean Squared Error
sns.barplot(
    x='Model',
    y='MSE',
    data=metrics_df,
    ax=ax[2]
).set_title('Mean Squared Error')

plt.tight_layout()
plt.show()

# Feature Importance

# 1. Decision Tree
feature_importance = pd.DataFrame({
    'Features': X_train.columns,
    'Importance': dtree.feature_importances_
})
feature_importance.sort_values(
    by='Importance',
    ascending=False,
    inplace=True
)

plt.figure(figsize=(10, 6))
sns.barplot(
    x='Importance',
    y='Features',
    data=feature_importance
).set_title('Decision Tree Feature Importance')
plt.show()

# 2. Random Forest
feature_importance = pd.DataFrame({
    'Features': X_train.columns,
    'Importance': rfc.feature_importances_
})
feature_importance.sort_values(
    by='Importance',
    ascending=False,
    inplace=True
)

plt.figure(figsize=(10, 6))
sns.barplot(
    x='Importance',
    y='Features',
    data=feature_importance
).set_title('Random Forest Feature Importance')
plt.show()

print("ashok")