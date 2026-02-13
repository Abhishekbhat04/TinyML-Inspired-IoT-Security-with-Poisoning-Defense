import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from data_generation import generate_iot_data

# Generate clean data
df = generate_iot_data()

# ---------------------------
# Inject Poisoning Attack
# ---------------------------

attack_indices = df[df["label"] == 1].index
num_poison = int(0.2 * len(attack_indices))
poison_indices = np.random.choice(attack_indices, num_poison, replace=False)
df.loc[poison_indices, "label"] = 0

print(f"Poisoned {num_poison} attack samples!")

# ---------------------------
# DEFENSE MECHANISM
# ---------------------------

# Compute normal traffic statistics
normal_data = df[df["label"] == 0]

mean_packet_size = normal_data["packet_size"].mean()
mean_packet_rate = normal_data["packet_rate"].mean()

# Reject suspicious "normal" samples
threshold_size = mean_packet_size + 2 * normal_data["packet_size"].std()
threshold_rate = mean_packet_rate + 2 * normal_data["packet_rate"].std()

# Remove suspicious samples
defended_df = df[
    ~(
        (df["label"] == 0) &
        (
            (df["packet_size"] > threshold_size) |
            (df["packet_rate"] > threshold_rate)
        )
    )
]

print(f"Removed {len(df) - len(defended_df)} suspicious samples!")

# ---------------------------
# Train on Defended Data
# ---------------------------

X = defended_df[["packet_size", "duration", "packet_rate"]]
y = defended_df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(max_depth=5, n_estimators=50, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\nConfusion Matrix After Defense:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report After Defense:")
print(classification_report(y_test, y_pred))
