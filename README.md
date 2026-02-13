# 🛡 TinyML-Inspired IoT Security with Poisoning Defense

## 📌 Project Overview

This project simulates an IoT edge security system capable of:

- 🔍 Detecting anomalous IoT network traffic  
- ⚠ Simulating training-time poisoning attacks  
- 🛡 Applying lightweight statistical defense mechanisms  
- 📊 Evaluating model robustness before and after attack  

The system is designed with **TinyML constraints in mind**, using lightweight computation suitable for edge devices.

---

## 🧠 Motivation

IoT devices are highly vulnerable to cyberattacks.  
Modern AI-based intrusion detection systems can themselves be attacked via **training-time poisoning**.

This project demonstrates:
- How machine learning models can be compromised  
- How lightweight defenses can restore robustness  
- How edge-friendly security mechanisms can be implemented  

---

## 🏗 System Architecture

IoT Devices → Edge Gateway → ML Model → Attack Detection → Defense Layer

### Components:

1. **IoT Traffic Simulation**
   - Packet Size
   - Duration
   - Packet Rate

2. **Anomaly Detection Model**
   - Random Forest (lightweight configuration)

3. **Poisoning Attack**
   - Label flipping of attack samples

4. **Defense Layer**
   - Statistical filtering
   - Mean & standard deviation thresholding

---

## 📂 Project Structure

