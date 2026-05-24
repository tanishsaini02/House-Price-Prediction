import time
import os

while True:
    print("Monitoring ML Application...")

    if os.path.exists("house_price_model.pkl"):
        print("Model File Exists ✅")

    else:
        print("Model File Missing ❌")

    time.sleep(5)