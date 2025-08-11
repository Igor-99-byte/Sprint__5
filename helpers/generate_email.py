import random
import time
import string

def generate_email():
    return f"test_{''.join(random.choices(string.ascii_lowercase, k=6))}_{int(time.time())}@example.com"