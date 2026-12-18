from importlib import import_module
import sys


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


def main() -> None:
    if (sys.prefix.find("poetry") != -1):
        print("[POETRY ENVIRONMENT DETECTED]")
    print("LOADING STATUS: Loading programs...")

    print("\nChecking dependencies:")
    valid: bool = check_pkgs(["pandas", "numpy", "requests", "matplotlib"])
    if (not valid):
        print("\nMissing dependencies - quitting program...")
        return

    pd = import_module("pandas")
    np = import_module("numpy")
    requests = import_module("requests")
    plt = import_module("matplotlib.pyplot")

    response = requests.get(
            "https://aisenseapi.com/services/v1/random_number/22/99")
    if (response.ok):
        d0: int = response.json().get("random_number") // 10
        d1: int = response.json().get("random_number") % 10
    else:
        d0 = 3
        d1 = 3
    matrix = np.random.rand(d0, d1)
    print("\nAnalyzing Matrix data...")
    df = pd.DataFrame(matrix)
    print("Processing 1000 data points...")
    df = df.apply(lambda x: x * 100, axis=1)
    matrix = df.to_numpy()
    print("Generating visualization...")
    fig, ax = plt.subplots()
    ax.plot(np.asarray(matrix))
    fig.savefig("matrix_analysis.png")
    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")
    plt.show()


if __name__ == "__main__":
    main()
