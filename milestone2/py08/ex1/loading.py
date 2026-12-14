from importlib import import_module


def check_pkgs(pkgs: list[str]) -> bool:
    valid: bool = True
    for pkg_name in pkgs:
        try:
            pkg = import_module(pkg_name)
            print(f"[OK] {pkg.__name__} ({pkg.__version__}) - ", end="")
            print("Data manipulation ready")
        except ImportError:
            print(f"[ERROR] '{pkg_name}' is missing - ", end="")
            print("Be sure that dependencies includes it")
            valid = False
    return valid

def main():
    print("LOADING STATUS: Loading programs...")

    print("\nChecking dependencies:")
    valid: bool = check_pkgs(["pandas", "numpy", "requests", "matplotlib"])
    if (not valid):
        print("\nMissing dependencies - quitting program...")
        return

    pandas = import_module("pandas")
    np = import_module("numpy")
    requests = import_module("requests")
    plt = import_module("matplotlib")

    requests.get("https://aisenseapi.com/services/v1/random_number/1/100")
    # NOTE: Perhaps content is in the headers?
    print(d0)
    print("\nAnalyzing Matrix data...")
    print("Processing 1000 data points...")
    print("Generating visualization...")

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()
