import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from data_generation import generate_iot_data

# Generate clean data
df = generate_iot_data()

X = df[["packet_size", "duration", "packet_rate"]]
y = df["label"]

# ---------------------------
# Inject Poisoning Attack
# ---------------------------

# Find attack samples
attack_indices = df[df["label"] == 1].index

# Select 20% of them to poison
num_poison = int(0.2 * len(attack_indices))
poison_indices = np.random.choice(attack_indices, num_poison, replace=False)

# Flip their labels to NORMAL (0)
df.loc[poison_indices, "label"] = 0

print(f"Poisoned {num_poison} attack samples!")

# Prepare poisoned dataset
X_poisoned = df[["packet_size", "duration", "packet_rate"]]
y_poisoned = df["label"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X_poisoned, y_poisoned, test_size=0.2, random_state=42
)

# Train model on poisoned data
model = RandomForestClassifier(max_depth=5, n_estimators=50, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)

print("\nConfusion Matrix After Poisoning:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report After Poisoning:")
print(classification_report(y_test, y_pred))
