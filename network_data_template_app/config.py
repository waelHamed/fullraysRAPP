"""This module handles environment variables"""

import os


# pylint: disable=too-many-locals
def get_config() -> dict[str, str]:
    """Extract configuration from environment variables."""
    container_name = get_os_env_string(
        "CONTAINER_NAME", "fullraysmapperfeb"
    )
    client_creds_mount_path = get_os_env_string("CLIENT_CREDS_MOUNT_PATH", "/var/run/secrets")
    client_id_file_name = get_os_env_string("CLIENT_ID_FILE_NAME", "clientId")
    client_secret_file_name = get_os_env_string("CLIENT_SECRET_FILE_NAME", "clientSecret")
    iam_client_id = _read_secret_file(os.path.join(client_creds_mount_path, client_id_file_name))
    iam_client_secret = _read_secret_file(os.path.join(client_creds_mount_path, client_secret_file_name))
    eic_host_url = get_os_env_string("EIC_HOST_URL", "")
    ca_cert_file_name = get_os_env_string("CA_CERT_FILE_NAME", "")
    ca_cert_file_path = get_os_env_string("CA_CERT_FILE_PATH", "")
    log_ctrl_file = get_os_env_string("LOG_CTRL_FILE", "")
    log_endpoint = get_os_env_string("LOG_ENDPOINT", "")
    app_key = get_os_env_string("APP_KEY", "")
    app_cert = get_os_env_string("APP_CERT", "")
    app_cert_file_path = get_os_env_string("APP_CERT_FILE_PATH", "")
    kafka_cert_file_path = get_os_env_string(
        "KAFKA_CERT_MOUNT_PATH", ""
    ) + get_os_env_string("KAFKA_CERT_FILE_NAME", "")
    max_retries = get_os_env_string("MAX_RETRIES", "5")
    retry_delay = get_os_env_string("RETRY_DELAY", "5")
    consumer_message_batch_size = validate_type(
        "CONSUMER_MESSAGE_BATCH_SIZE", int, "1000"
    )
    consumer_timeout = validate_type("CONSUMER_TIMEOUT", float, "1.0")

    config = {
        "container_name": container_name,
        "service_name": f"rapp-{container_name}",
        "iam_client_id": iam_client_id,
        "iam_client_secret": iam_client_secret,
        "eic_host_url": eic_host_url,
        "ca_cert_file_name": ca_cert_file_name,
        "ca_cert_file_path": ca_cert_file_path,
        "log_ctrl_file": log_ctrl_file,
        "log_endpoint": log_endpoint,
        "app_key": app_key,
        "app_cert": app_cert,
        "app_cert_file_path": app_cert_file_path,
        "kafka_cert_file_path": kafka_cert_file_path,
        "max_retries": max_retries,
        "retry_delay": retry_delay,
        "consumer_message_batch_size": consumer_message_batch_size,
        "consumer_timeout": consumer_timeout,
    }
    return config


def validate_type(env_variable, expected_type, default):
    """
    Validates if the given value is of the expected type.
    If not, returns the default value.
    """
    try:
        value = get_os_env_string(env_variable, "")
        if expected_type == int:
            return int(value)
        if expected_type == float:
            return float(value)
        raise TypeError("Unsupported type for validation")
    except (ValueError, TypeError):
        return default


def _read_secret_file(file_path: str) -> str:
    """Read a secret value from a mounted file. Returns empty string if file not found."""
    try:
        with open(file_path, "r") as f:
            return f.read().strip()
    except FileNotFoundError:
        return ""


def get_os_env_string(env_name: str, default_value: str) -> str:
    """Return the value for a given environment variable."""
    return os.getenv(env_name, default_value).strip()
