import numpy as np
import pandas as pd

def generate_iot_data(n_samples=2000):
    np.random.seed(42)

    # Normal Traffic
    normal_packet_size = np.random.normal(300, 50, n_samples//2)
    normal_duration = np.random.normal(2, 0.5, n_samples//2)
    normal_packet_rate = np.random.normal(20, 5, n_samples//2)

    normal_labels = np.zeros(n_samples//2)

    # Attack Traffic
    attack_packet_size = np.random.normal(1200, 200, n_samples//2)
    attack_duration = np.random.normal(10, 2, n_samples//2)
    attack_packet_rate = np.random.normal(100, 20, n_samples//2)

    attack_labels = np.ones(n_samples//2)

    # Combine
    packet_size = np.concatenate([normal_packet_size, attack_packet_size])
    duration = np.concatenate([normal_duration, attack_duration])
    packet_rate = np.concatenate([normal_packet_rate, attack_packet_rate])
    labels = np.concatenate([normal_labels, attack_labels])

    df = pd.DataFrame({
        "packet_size": packet_size,
        "duration": duration,
        "packet_rate": packet_rate,
        "label": labels
    })

    return df
