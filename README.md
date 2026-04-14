# Context-Aware Adaptive Encryption System

## Overview
This project implements a context-aware adaptive encryption system that dynamically selects the most suitable encryption algorithm based on real-time system conditions. 

Traditional encryption systems use a fixed algorithm, which may not be efficient in environments with limited resources. This system addresses that limitation by adapting encryption strategies using parameters such as CPU usage, battery level, and network type.

The goal is to balance **security** and **performance** in dynamic environments like IoT and edge computing systems.

---

## Key Features

- Dynamic selection of encryption algorithms:
  - AES-128 (balanced performance)
  - AES-256 (high security)
  - ChaCha20 (lightweight and fast)

- Real-time context monitoring:
  - CPU usage
  - Battery level
  - Network type

- Rule-based decision engine

- Encryption and decryption support

- Data integrity verification using SHA-256

- Performance evaluation:
  - Latency
  - Throughput
  - CPU usage

---

## System Workflow

1. User provides input (text, file, or sample data)
2. System collects context information
3. Decision engine selects the best algorithm
4. Data is encrypted
5. Data is decrypted for verification
6. Performance metrics are calculated

---

## Technologies Used

- **Language:** Python 3
- **Libraries:**
  - PyCryptodome (encryption)
  - psutil (system monitoring)
  - hashlib (integrity verification)
  - time (performance measurement)
  - statistics (analysis)

---

## Installation

Make sure Python 3 is installed.

Install required libraries:

```bash
pip install pycryptodome psutil

run the script
python your_script_name.py
