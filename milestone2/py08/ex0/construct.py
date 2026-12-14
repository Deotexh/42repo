import sys
import site
import os

if __name__ == "__main__":
    is_venv: bool = sys.prefix != sys.base_prefix
    print("\nMATRIX STATUS: ", end="")
    if (is_venv):
        print("Welcome to the construct\n")
    else:
        print("You're still plugged in\n")

    if (is_venv):
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")
        print("\nPackage installation path:")
        print(site.getsitepackages()[0])
    else:
        print(f"Current Python: {os.path.realpath(sys.executable)}")
        print("Virtual Environment: None detected")

        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")

        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        print("\nThen run this program again.")
