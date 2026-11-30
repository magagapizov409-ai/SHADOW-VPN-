class VPNProvisioningNotConfigured(RuntimeError):
    pass

class VPNProvisioner:
    # Connect this interface to the real VPN control plane after choosing the protocol.
    # Never expose private server keys or put secrets in Telegram messages or source control.
    async def create_subscription(self, account_id: str, plan_code: str) -> str:
        raise VPNProvisioningNotConfigured(
            "VPN provisioning is not configured. No real VPN link can be issued yet."
        )

    async def revoke_subscription(self, account_id: str) -> None:
        raise VPNProvisioningNotConfigured("VPN provisioning is not configured.")
