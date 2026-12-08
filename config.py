import os


def load_env(path=".env"):
    settings = {"APP_NAME": "Marks Tool", "PASS_MARK": "40"}
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                settings[key.strip()] = value.strip()
    return settings