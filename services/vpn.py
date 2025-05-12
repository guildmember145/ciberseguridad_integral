import os


def setup_vpn():
    encryption = os.getenv("VPN_ENCRYPTION", "aes-256-cbc")
    dh_group = os.getenv("VPN_DH_GROUP", "14")
    remote_endpoint = os.getenv("VPN_REMOTE_ENDPOINT", "vpn.example.com")

    config_details = {
        "encryption": encryption,
        "dh_group": dh_group,
        "remote_endpoint": remote_endpoint,
    }
    # Aquí se integraría la lógica real de configuración de la VPN
    print("Configurando VPN con:", config_details)
    return "VPN configurado"
