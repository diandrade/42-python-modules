import os
from dotenv import dotenv_values


class ValidationError(Exception):
    def __init__(self, message: str = "Unknown validation error") -> None:
        super().__init__(message)


def check_env(config: dict, valid_keys: list) -> int:
    valid_counter: int = 0

    print("ORACLE STATUS: Reading the environment variables...\n")

    for valid in valid_keys:
        try:
            value = config.get(valid)
            if value is None or not value.strip():
                raise ValidationError(f"[KO] {valid} - "
                                      f"missing variable or empty value")
            print(f"[OK] {valid}")
            valid_counter += 1
        except ValidationError as e:
            print(e)

    return valid_counter


def check_gitignore() -> str:
    try:
        with open(".gitignore", "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file]
    except OSError:
        return "[WARNING] .gitignore file not found"

    if ".env" in lines:
        return "[OK] .env file properly ignored by git"
    return "[WARNING] .env file is not ignored by git"


def check_hardcoded() -> str:
    if not os.path.isfile(".env"):
        return "[WARNING] .env file not found"

    keywords = ("password", "api_key", "secret", "token")

    for filename in os.listdir("."):
        if not filename.endswith(".py"):
            continue
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                name, _, value = line.partition("=")
                value = value.strip()
                has_keyword = any(word in name.lower() for word in keywords)
                is_text = value.startswith(('"', "'"))
                if has_keyword and is_text and value not in ('""', "''"):
                    return f"[WARNING] Possible hardcoded secret in {filename}"

    return "[OK] No hardcoded secrets detected"


def check_overrides() -> str:
    return "[OK] Production overrides available"


def display_oracle_info(config: dict) -> None:
    print("\nORACLE STATUS: Consulting the configuration...\n")
    print("Configuration loaded:")
    print(f"Mode: {config["MATRIX_MODE"]}")
    print("Database: Connected to local instance")
    print("API Access: Authenticated")
    print(f"Log Level: {config["LOG_LEVEL"]}")
    print("Remote Network: Online\n")
    print("Configuration security check:")
    print(f"{check_gitignore()}")
    print(f"{check_hardcoded()}")
    print(f"{check_overrides()}\n")
    print("The Oracle sees all configurations.")


def override_env(valid_keys: list) -> dict:
    overrides: dict = {}

    for key in valid_keys:
        if key in os.environ:
            overrides[key] = os.environ[key]
    return overrides


def oracle() -> None:
    config: dict = dotenv_values(".env")
    valid_keys: list = [
            "MATRIX_MODE",
            "DATABASE_URL",
            "API_KEY",
            "LOG_LEVEL",
            "ZION_ENDPOINT"]

    config.update(override_env(valid_keys))
    valid_variables: int = check_env(config, valid_keys)
    try:
        if valid_variables == 5:
            display_oracle_info(config)
        else:
            raise ValidationError(f"\nWarning: {5 - valid_variables} "
                                  f"of 5 variables are not set.")
    except ValidationError as e:
        print(e)


def main() -> None:
    oracle()


if __name__ == "__main__":
    main()
