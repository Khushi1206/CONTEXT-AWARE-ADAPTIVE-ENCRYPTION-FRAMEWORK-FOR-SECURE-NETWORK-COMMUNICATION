# ============================================================
# Context-Aware Adaptive Encryption System
# ============================================================

import subprocess, sys
subprocess.check_call([sys.executable, "-m", "pip", "install", "pycryptodome", "psutil", "-q"])

import os
import time
import psutil
import hashlib
import statistics
from typing import Tuple

from Crypto.Cipher import AES, ChaCha20
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes


# ------------------------------------------------------------
# Input Module
# ------------------------------------------------------------

def get_user_input() -> bytes:
    print("\n" + "=" * 50)
    print("Input Data Module")
    print("=" * 50)

    print("1. Type a text message")
    print("2. Enter a file path")
    print("3. Use sample data")

    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "1":
        msg = input("Enter your message: ").strip()
        if not msg:
            msg = "Default test message for encryption."
        data = msg.encode()

    elif choice == "2":
        path = input("Enter file path: ").strip()
        try:
            with open(path, "rb") as f:
                data = f.read()
            print(f"File loaded: {len(data)} bytes")
        except:
            print("Could not read file. Using default message.")
            data = b"Fallback message for encryption testing."

    else:
        data = ("Adaptive encryption improves efficiency and security. " * 10).encode()
        print(f"Sample data generated: {len(data)} bytes")

    print(f"\nData size: {len(data)} bytes")
    return data


# ------------------------------------------------------------
# Context Monitoring
# ------------------------------------------------------------

def get_battery_level() -> float:
    try:
        battery = psutil.sensors_battery()
        if battery:
            return battery.percent
    except:
        pass

    return float(input("Enter battery % (default 75): ") or 75)


def get_network_type() -> str:
    print("\nSelect network type:")
    print("1. WiFi")
    print("2. Mobile Data")
    print("3. Secure Network")

    choice = input("Choice (1/2/3): ").strip() or "1"
    mapping = {"1": "wifi", "2": "mobile", "3": "secure"}
    return mapping.get(choice, "wifi")


def collect_context() -> dict:
    print("\nCollecting system context...")

    cpu_usage = psutil.cpu_percent(interval=1)
    battery = get_battery_level()
    network = get_network_type()

    print(f"CPU: {cpu_usage:.1f}% | Battery: {battery:.1f}% | Network: {network}")

    return {
        "cpu_usage": cpu_usage,
        "battery_level": battery,
        "network_type": network
    }


# ------------------------------------------------------------
# Decision Engine
# ------------------------------------------------------------

def decide_algorithm(context: dict) -> Tuple[str, str]:
    cpu = context["cpu_usage"]
    batt = context["battery_level"]
    net = context["network_type"]

    if net == "secure":
        return "AES-256", "Secure network → using maximum security"

    if cpu > 70 or batt < 20:
        return "AES-128", "High load → conserving resources"

    if cpu < 40 and batt >= 60:
        return "AES-256", "Low load → using strong encryption"

    return "ChaCha20", "Moderate conditions → balanced choice"


def print_decision(algo, reason, context):
    print("\nSelected Algorithm:", algo)
    print("Reason:", reason)


# ------------------------------------------------------------
# Encryption Module
# ------------------------------------------------------------

def encrypt_aes_128(data: bytes):
    key = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC)
    ct = cipher.encrypt(pad(data, AES.block_size))
    return ct, {"key": key, "iv": cipher.iv, "algo": "AES-128"}


def encrypt_aes_256(data: bytes):
    key = get_random_bytes(32)
    cipher = AES.new(key, AES.MODE_CBC)
    ct = cipher.encrypt(pad(data, AES.block_size))
    return ct, {"key": key, "iv": cipher.iv, "algo": "AES-256"}


def encrypt_chacha20(data: bytes):
    key = get_random_bytes(32)
    nonce = get_random_bytes(12)
    cipher = ChaCha20.new(key=key, nonce=nonce)
    ct = cipher.encrypt(data)
    return ct, {"key": key, "nonce": nonce, "algo": "ChaCha20"}


def encrypt(data, algorithm):
    start = time.perf_counter()

    if algorithm == "AES-128":
        ct, params = encrypt_aes_128(data)
    elif algorithm == "AES-256":
        ct, params = encrypt_aes_256(data)
    else:
        ct, params = encrypt_chacha20(data)

    latency = (time.perf_counter() - start) * 1000
    return ct, params, latency


def decrypt(ct, params):
    algo = params["algo"]

    if algo in ["AES-128", "AES-256"]:
        cipher = AES.new(params["key"], AES.MODE_CBC, iv=params["iv"])
        return unpad(cipher.decrypt(ct), AES.block_size)

    elif algo == "ChaCha20":
        cipher = ChaCha20.new(key=params["key"], nonce=params["nonce"])
        return cipher.decrypt(ct)


# ------------------------------------------------------------
# Integrity Check
# ------------------------------------------------------------

def verify_integrity(data, algorithm):
    ct, params, _ = encrypt(data, algorithm)
    recovered = decrypt(ct, params)

    print("\nIntegrity Check:",
          "PASS" if recovered == data else "FAIL")


# ------------------------------------------------------------
# Performance Measurement
# ------------------------------------------------------------

def measure_performance(data, algorithm, runs=10):
    latencies = []

    for _ in range(runs):
        _, _, lat = encrypt(data, algorithm)
        latencies.append(lat)

    return {
        "avg": statistics.mean(latencies),
        "min": min(latencies),
        "max": max(latencies)
    }


# ------------------------------------------------------------
# Main System
# ------------------------------------------------------------

def run_system():
    data = get_user_input()
    context = collect_context()

    algo, reason = decide_algorithm(context)
    print_decision(algo, reason, context)

    ct, params, latency = encrypt(data, algo)
    print(f"\nEncryption time: {latency:.4f} ms")

    verify_integrity(data, algo)

    perf = measure_performance(data, algo)
    print("\nPerformance:")
    print(perf)


if __name__ == "__main__":
    run_system()
