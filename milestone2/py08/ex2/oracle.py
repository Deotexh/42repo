import os
from dotenv import load_dotenv


class Logger():
    red: str = "\033[31m"
    yellow: str = "\033[33m"
    blue: str = "\033[96m"
    reset: str = "\033[0m"

    def __init__(self, log_level: str) -> None:
        self._log_level = log_level.casefold()

    def info(self, message: str) -> None:
        if (self._log_level != "debug"):
            return
        print(f"{self.blue}[INFO] {message}{self.reset}")

    def warn(self, message: str) -> None:
        print(f"{self.yellow}[WARN] {message}{self.reset}")

    def error(self, message: str) -> None:
        print(f"{self.red}[ERROR] {message}{self.reset}")


def is_url(url: str) -> bool:
    return (url.startswith("https:") or url.startswith("http:"))


def check_env() -> bool:
    print("\nConfiguration loaded:")
    is_valid: bool = True

    mode: str = str(os.getenv("MATRIX_MODE")).casefold()
    print(" Mode: ", end="")
    if (mode == "production" or mode == "development"):
        print(mode)
    else:
        is_valid = False
        print("INCORRECT MODE SET")

    db_url: str = str(os.getenv("DATABASE_URL"))
    print(" Database: ", end="")
    if ("DATABASE_URL" in os.environ and is_url(db_url)):
        print("Connected")
    else:
        is_valid = False
        print("Offline")

    print(" API Access: ", end="")
    if (not is_url(db_url)):
        print("Missing Database URL")
        is_valid = False
    elif ("API_KEY" in os.environ and os.getenv("API_KEY") != ""):
        print("Authenticated")
    else:
        is_valid = False
        print("Missing/incorrect key")

    log_level: str = str(os.getenv("LOG_LEVEL")).casefold()
    print(" Log Level: ", end="")
    if (log_level == "debug" or log_level == "release"):
        print(log_level)
    else:
        is_valid = False
        print("INCORRECT LOG_LEVEL SET")

    zion_endpoint: str = str(os.getenv("ZION_ENDPOINT"))
    print(" Zion Network: ", end="")
    if ("ZION_ENDPOINT" in os.environ and is_url(zion_endpoint)):
        print("Online")
    else:
        is_valid = False
        print("Offline")
    return is_valid


def access_db(url: str, api_key: str = "") -> str:
    if ("42" in api_key):
        return "ERROR"
    else:
        return "MySuperContent"


def send_zion(network: str, content: str) -> None:
    return


# TODO: Understand env
def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")
    load_dotenv()
    is_env_valid: bool = check_env()
    if (not is_env_valid):
        print("\n[ERROR] .env not properly configured")
        print(" Aborting program...")
        return
    print("[OK] .env file properly configured!")
    print("\nThe Oracle sees all configurations.")

    mode: str = str(os.getenv("MATRIX_MODE"))
    db: str = str(os.getenv("DATABASE_URL"))
    api_key: str = str(os.getenv("API_KEY"))
    logger: Logger = Logger(str(os.getenv("LOG_LEVEL")))

    print("\nAccessing database...")
    if (mode == "development"):
        logger.info(f"URL: {db}")
        logger.info(f"API KEY: {api_key}")
    content: str = access_db(db, api_key)
    if (content == "ERROR"):
        print()
        logger.error("Couldn't get content from database!")
        logger.error("Program will abort.")
        return

    print("\nHandling content...")
    if (mode == "production"):
        send_zion(str(os.getenv("ZION_ENDPOINT")), content)
        logger.info(" Content sent to Zion")
    else:
        logger.warn("Currently in development mode, "
                    + "content is kept local and not sent to the Zion Network")
        print("Content:", content)
    print("Handled!")


if __name__ == "__main__":
    main()
