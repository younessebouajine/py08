import sys
import importlib


def get_package_version(package_name: str) -> str | None:
    try:
        module = importlib.import_module(package_name)
        return getattr(module, "__version__", "unknown")
    except ImportError:
        return None


def check_dependencies() -> bool:
    print("Checking dependencies:")

    dependencies = {
        "pandas": "Data manipulation ready",
        "requests": "Network access ready",
        "matplotlib": "Visualization ready",
        "numpy": "Numerical computations ready",
    }

    all_installed = True

    for package_name, message in dependencies.items():
        version = get_package_version(package_name)
        if version is None:
            print(f"[MISSING] {package_name} - Not installed")
            all_installed = False
        else:
            if package_name != "numpy":
                print(f"[OK] {package_name} ({version}) - {message}")

    return all_installed


def show_install_instructions() -> None:
    print("\nSome dependencies are missing.")
    print("Install with pip:")
    print("pip install -r requirements.txt")
    print("Or with Poetry:")
    print("poetry install")


def analyze_matrix_data() -> None:
    pd = importlib.import_module("pandas")
    np = importlib.import_module("numpy")
    plt = importlib.import_module("matplotlib.pyplot")
    requests = importlib.import_module("requests")

    print("\nAnalyzing Matrix data...")

    url = ("https://api.coingecko.com/api/v3/coins/bitcoin/"
           "market_chart?vs_currency=usd&days=7&interval=daily")

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        prices = [item[1] for item in data["prices"]]
        df = pd.DataFrame({"price": prices})

        print("Max:", np.max(df["price"]))
        print("Min:", np.min(df["price"]))

        plt.plot(df["price"])
        plt.savefig("matrix_analysis.png")

        print("\nAnalysis complete!")
        print("Results saved to: matrix_analysis.png")

    except Exception as e:
        print(e)


def main() -> None:
    print("\nLOADING STATUS: Loading programs...\n")

    if not check_dependencies():
        show_install_instructions()
        return

    analyze_matrix_data()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(1)
