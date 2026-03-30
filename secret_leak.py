import os


def get_aws_secret_key() -> str:
    """Read AWS secret from environment instead of hardcoding it in source."""
    secret = os.getenv("AWS_SECRET_KEY")
    if not secret:
        raise ValueError("AWS_SECRET_KEY environment variable is not set.")
    return secret


def connect() -> None:
    """Connect without exposing secret material in logs."""
    _ = get_aws_secret_key()
    print("Connecting with configured AWS credentials.")
