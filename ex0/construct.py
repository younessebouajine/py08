import sys
import os
import site


def main() -> None:
    # Check if the program is running inside a virtual environment
    in_venv = sys.prefix != sys.base_prefix
    package_paths = site.getsitepackages()
    current_package_path = package_paths[0] if package_paths else "Not found"

    if in_venv:
        # Get the name of the virtual environment folder
        env_name = os.path.basename(sys.prefix)

        print("\nMATRIX STATUS: Welcome to the construct")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")
        print("\npackage installation path:")
        print(current_package_path)
    else:
        print("\nMATRIX STATUS: You're still plugged in")
        print(f"\nCurrent Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print("\nTo enter the construct, run:")
        print("python3 -m venv matrix_env")
        print("source matrix_env/bin/activate  # On Unix")
        print("matrix_env\nScripts\nactivate   # On Windows")
        print("\nThen run this program again.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
