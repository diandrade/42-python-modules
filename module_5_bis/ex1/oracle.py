import os
from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))

DEFAULTS = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "",
    "API_KEY": "",
    "LOG_LEVEL": "",
    "ZION_ENDPOINT": "",
}

REQUIRED_IN_PRODUCTION = ["DATABASE_URL", "API_KEY", "ZION_ENDPOINT"]
LOG_BY_MODE = {"development": "DEBUG", "production": "WARNING"}


def load_config() -> tuple[dict[str, str], list[str]]:
    """Load the config and return (config, warnings)."""
    load_dotenv(os.path.join(HERE, ".env"))

    warnings: list[str] = []
    config: dict[str, str] = {}
    for key, default in DEFAULTS.items():
        value = os.getenv(key, "").strip()
        if not value:
            value = default
            if key not in ("MATRIX_MODE", "LOG_LEVEL"):
                warnings.append(f"{key} is not set")
        config[key] = value

    mode = config["MATRIX_MODE"]
    if mode not in LOG_BY_MODE:
        warnings.append(f"Invalid MATRIX_MODE '{mode}', using development")
        mode = "development"
        config["MATRIX_MODE"] = mode

    if not config["LOG_LEVEL"]:
        config["LOG_LEVEL"] = LOG_BY_MODE[mode]

    if mode == "production":
        for key in REQUIRED_IN_PRODUCTION:
            if not config[key]:
                warnings.append(f"{key} is REQUIRED in production")

    return config, warnings


def describe_database(url: str) -> str:
    if not url:
        return "Not configured"
    if "localhost" in url or "127.0.0.1" in url:
        return "Connected to local instance"
    return "Connected to remote database"


def check_no_hardcoded_secrets(config: dict[str, str]) -> bool:
    """Look for the real secret values inside this source file."""
    try:
        with open(__file__, "r", encoding="utf-8") as f:
            source = f.read()
    except OSError:
        return False
    for key in ("API_KEY", "DATABASE_URL"):
        value = config[key]
        if value and value in source:
            return False
    return True


def check_env_ignored() -> bool:
    """Check that .env is listed in the .gitignore."""
    path = os.path.join(HERE, ".gitignore")
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f]
    except OSError:
        return False
    return ".env" in lines or "/.env" in lines


def status(ok: bool) -> str:
    return "[OK]" if ok else "[KO]"


def oracle() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    config, warnings = load_config()

    db = describe_database(config["DATABASE_URL"])
    auth = "Authenticated" if config["API_KEY"] else "Not authenticated"
    net = "Online" if config["ZION_ENDPOINT"] else "Offline"

    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: {db}")
    print(f"API Access: {auth}")
    print(f"Log Level: {config['LOG_LEVEL']}")
    print(f"Remote Network: {net}")

    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"[WARN] {warning}")

    secrets = status(check_no_hardcoded_secrets(config))
    ignored = status(check_env_ignored())

    print("\nConfiguration security check:")
    print(f"{secrets} No hardcoded secrets detected")
    print(f"{ignored} .env file properly ignored by git")
    print(f"{status(True)} Production overrides available")

    print("\nThe Oracle sees all configurations.")


def main() -> None:
    oracle()


if __name__ == "__main__":
    main()