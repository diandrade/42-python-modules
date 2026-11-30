import os
import site
import sys


def in_venv() -> None:
    return sys.prefix != sys.base_prefix


def display_env_false() -> None:
    python_path = sys.executable

    print("\nLABORATORY STATUS: You are working in the open\n")
    print(f"Current Python: {python_path}")
    print("Virtual Environment: None detected\n")
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.\n")
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows\n")
    print("Then run this program again.")


def display_env_true() -> None:
    python_path = sys.executable
    env_path = sys.prefix
    env_name = os.path.basename(env_path)
    site_packages = site.getsitepackages()[0]

    print("\nLABORATORY STATUS: The laboratory is sealed\n")
    print(f"Current Python: {python_path}")
    print(f"Virtual Environment: {env_name}")
    print(f"Environment Path: {env_path}\n")
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.\n")
    print("Reagent installation path:")
    print(site_packages)


def display_env_status_info(is_env: bool) -> None:
    if not is_env:
        display_env_false()

    else:
        display_env_true()


def construct() -> None:
    is_venv: bool = in_venv()

    display_env_status_info(is_venv)


def main() -> None:
    construct()


if __name__ == "__main__":
    main()
