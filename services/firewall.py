import os


def config_firewall():
    # Obtener las variables de entorno para la configuración
    default_policy = os.getenv("FIREWALL_DEFAULT_POLICY", "DROP")
    allowed_ips = os.getenv("FIREWALL_ALLOWED_IPS", "").split(',')
    logging_env = os.getenv("FIREWALL_LOGGING_ENABLED", "false").lower()
    logging_enabled = logging_env in ["true", "1"]

    config_details = {
        "default_policy": default_policy,
        "allowed_ips": allowed_ips,
        "logging_enabled": logging_enabled,
    }
    # Aquí se integraría la lógica real de configuración del firewall
    print("Configurando firewall con:", config_details)
    return "Firewall configurado"
