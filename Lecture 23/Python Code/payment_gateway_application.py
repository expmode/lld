import random
from abc import ABC, abstractmethod
from enum import Enum


class PaymentRequest:
    def __init__(self, sender: str, reciever: str, amt: float, curr: str) -> None:
        self.sender = sender
        self.reciever = reciever
        self.amount = amt
        self.currency = curr


class BankingSystem(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        pass


class PaytmBankingSystem(BankingSystem):
    def process_payment(self, amount: float) -> bool:
        r = random.randint(0, 99)
        return r < 80


class RazorpayBankingSystem(BankingSystem):
    def process_payment(self, amount: float) -> bool:
        print(f"[BankingSystem-Razorpay] Processing payment of {amount}...")
        r = random.randint(0, 99)
        return r < 90


class PaymentGateway(ABC):
    def __init__(self) -> None:
        self.banking_system: BankingSystem | None = None

    def process_payment(self, request: PaymentRequest) -> bool:
        if not self.validate_payment(request):
            print(f"[PaymentGateway] Validation failed for {request.sender}.")
            return False
        if not self.initiate_payment(request):
            print(f"[PaymentGateway] Initiation failed for {request.sender}.")
            return False
        if not self.confirm_payment(request):
            print(f"[PaymentGateway] Confirmation failed for {request.sender}.")
            return False
        return True

    @abstractmethod
    def validate_payment(self, request: PaymentRequest) -> bool:
        pass

    @abstractmethod
    def initiate_payment(self, request: PaymentRequest) -> bool:
        pass

    @abstractmethod
    def confirm_payment(self, request: PaymentRequest) -> bool:
        pass


class PaytmGateway(PaymentGateway):
    def __init__(self) -> None:
        super().__init__()
        self.banking_system = PaytmBankingSystem()

    def validate_payment(self, request: PaymentRequest) -> bool:
        print(f"[Paytm] Validating payment for {request.sender}.")
        if request.amount <= 0 or request.currency != "INR":
            return False
        return True

    def initiate_payment(self, request: PaymentRequest) -> bool:
        print(
            f"[Paytm] Initiating payment of {request.amount} "
            f"{request.currency} for {request.sender}."
        )
        assert self.banking_system is not None
        return self.banking_system.process_payment(request.amount)

    def confirm_payment(self, request: PaymentRequest) -> bool:
        print(f"[Paytm] Confirming payment for {request.sender}.")
        return True


class RazorpayGateway(PaymentGateway):
    def __init__(self) -> None:
        super().__init__()
        self.banking_system = RazorpayBankingSystem()

    def validate_payment(self, request: PaymentRequest) -> bool:
        print(f"[Razorpay] Validating payment for {request.sender}.")
        if request.amount <= 0:
            return False
        return True

    def initiate_payment(self, request: PaymentRequest) -> bool:
        print(
            f"[Razorpay] Initiating payment of {request.amount} "
            f"{request.currency} for {request.sender}."
        )
        assert self.banking_system is not None
        return self.banking_system.process_payment(request.amount)

    def confirm_payment(self, request: PaymentRequest) -> bool:
        print(f"[Razorpay] Confirming payment for {request.sender}.")
        return True


class PaymentGatewayProxy(PaymentGateway):
    def __init__(self, gateway: PaymentGateway, max_retries: int) -> None:
        super().__init__()
        self.real_gateway = gateway
        self.retries = max_retries

    def process_payment(self, request: PaymentRequest) -> bool:
        result = False
        for attempt in range(self.retries):
            if attempt > 0:
                print(
                    f"[Proxy] Retrying payment (attempt {attempt + 1}) "
                    f"for {request.sender}."
                )
            result = self.real_gateway.process_payment(request)
            if result:
                break
        if not result:
            print(
                f"[Proxy] Payment failed after {self.retries} "
                f"attempts for {request.sender}."
            )
        return result

    def validate_payment(self, request: PaymentRequest) -> bool:
        return self.real_gateway.validate_payment(request)

    def initiate_payment(self, request: PaymentRequest) -> bool:
        return self.real_gateway.initiate_payment(request)

    def confirm_payment(self, request: PaymentRequest) -> bool:
        return self.real_gateway.confirm_payment(request)


class GatewayType(Enum):
    PAYTM = 1
    RAZORPAY = 2


class GatewayFactory:
    _instance: "GatewayFactory | None" = None

    def __init__(self) -> None:
        pass

    @classmethod
    def get_instance(cls) -> "GatewayFactory":
        if cls._instance is None:
            cls._instance = GatewayFactory()
        return cls._instance

    def get_gateway(self, gateway_type: GatewayType) -> PaymentGateway:
        if gateway_type == GatewayType.PAYTM:
            payment_gateway = PaytmGateway()
            return PaymentGatewayProxy(payment_gateway, 3)
        payment_gateway = RazorpayGateway()
        return PaymentGatewayProxy(payment_gateway, 1)


class PaymentService:
    _instance: "PaymentService | None" = None

    def __init__(self) -> None:
        self.gateway: PaymentGateway | None = None

    @classmethod
    def get_instance(cls) -> "PaymentService":
        if cls._instance is None:
            cls._instance = PaymentService()
        return cls._instance

    def set_gateway(self, gateway: PaymentGateway) -> None:
        self.gateway = gateway

    def process_payment(self, request: PaymentRequest) -> bool:
        if self.gateway is None:
            print("[PaymentService] No payment gateway selected.")
            return False
        return self.gateway.process_payment(request)


class PaymentController:
    _instance: "PaymentController | None" = None

    def __init__(self) -> None:
        pass

    @classmethod
    def get_instance(cls) -> "PaymentController":
        if cls._instance is None:
            cls._instance = PaymentController()
        return cls._instance

    def handle_payment(self, gateway_type: GatewayType, req: PaymentRequest) -> bool:
        payment_gateway = GatewayFactory.get_instance().get_gateway(gateway_type)
        PaymentService.get_instance().set_gateway(payment_gateway)
        return PaymentService.get_instance().process_payment(req)


if __name__ == "__main__":
    req1 = PaymentRequest("Aditya", "Shubham", 1000.0, "INR")

    print("Processing via Paytm")
    print("------------------------------")
    res1 = PaymentController.get_instance().handle_payment(GatewayType.PAYTM, req1)
    print(f"Result: {'SUCCESS' if res1 else 'FAIL'}")
    print("------------------------------\n")

    req2 = PaymentRequest("Shubham", "Aditya", 500.0, "USD")

    print("Processing via Razorpay")
    print("------------------------------")
    res2 = PaymentController.get_instance().handle_payment(GatewayType.RAZORPAY, req2)
    print(f"Result: {'SUCCESS' if res2 else 'FAIL'}")
    print("------------------------------")
