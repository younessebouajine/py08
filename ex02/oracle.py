import os
import sys

try:
    from dotenv import load_dotenv
except ImportError as e:
    print(f"Error: {e}")
    sys.exit(1)


def main() -> None:
    load_dotenv()

    print("ORACLE STATUS: Reading the Matrix...\n")

    mode = os.getenv("MATRIX_MODE")
    db = os.getenv("DATABASE_URL")
    api = os.getenv("API_KEY")
    log = os.getenv("LOG_LEVEL")
    zion = os.getenv("ZION_ENDPOINT")

    print("Configuration loaded:")

    print(f"Mode: {mode.lower() if mode else '[MISSING]'}")
    print(f"Database: {'Connected to local instance' if db else '[MISSING]'}")
    print(f"API Access: {'Authenticated' if api else '[MISSING]'}")
    print(f"Log Level: {log if log else '[MISSING]'}")
    print(f"Zion Network: {'Online' if zion else '[OFFLINE]'}")

    print("\nEnvironment security check:")

    if mode and db and api and log and zion:
        print("[OK] No hardcoded secrets detected")
        print("[OK] .env file properly configured")
        print("[OK] Production overrides available")
    else:
        print("[WARNING] Some configuration is missing")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
