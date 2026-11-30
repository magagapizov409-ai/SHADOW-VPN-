class PaymentProviderNotConfigured(RuntimeError):
    pass

class PaymentGateway:
    async def create_checkout(self, user_id: int, plan_code: str, amount_rub: int) -> str:
        raise PaymentProviderNotConfigured(
            "Payments are not configured. No charge has been made."
        )

    def verify_webhook(self, headers: dict, body: bytes) -> dict:
        raise PaymentProviderNotConfigured("Webhook verification is not configured.")
