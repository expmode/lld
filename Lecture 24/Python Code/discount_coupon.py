import threading
from abc import ABC, abstractmethod
from enum import Enum


class DiscountStrategy(ABC):
    @abstractmethod
    def calculate(self, base_amount: float) -> float:
        pass


class FlatDiscountStrategy(DiscountStrategy):
    def __init__(self, amt: float) -> None:
        self.amount = amt

    def calculate(self, base_amount: float) -> float:
        return min(self.amount, base_amount)


class PercentageDiscountStrategy(DiscountStrategy):
    def __init__(self, pct: float) -> None:
        self.percent = pct

    def calculate(self, base_amount: float) -> float:
        return (self.percent / 100.0) * base_amount


class PercentageWithCapStrategy(DiscountStrategy):
    def __init__(self, pct: float, cap_val: float) -> None:
        self.percent = pct
        self.cap = cap_val

    def calculate(self, base_amount: float) -> float:
        disc = (self.percent / 100.0) * base_amount
        return self.cap if disc > self.cap else disc


class StrategyType(Enum):
    FLAT = 1
    PERCENT = 2
    PERCENT_WITH_CAP = 3


class DiscountStrategyManager:
    _instance: "DiscountStrategyManager | None" = None
    _lock = threading.Lock()

    def __init__(self) -> None:
        pass

    @classmethod
    def get_instance(cls) -> "DiscountStrategyManager":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = DiscountStrategyManager()
        return cls._instance

    def get_strategy(
        self, strategy_type: StrategyType, param1: float, param2: float
    ) -> DiscountStrategy | None:
        match strategy_type:
            case StrategyType.FLAT:
                return FlatDiscountStrategy(param1)
            case StrategyType.PERCENT:
                return PercentageDiscountStrategy(param1)
            case StrategyType.PERCENT_WITH_CAP:
                return PercentageWithCapStrategy(param1, param2)
            case _:
                return None


class Product:
    def __init__(self, name: str, category: str, price: float) -> None:
        self.name = name
        self.category = category
        self.price = price

    def get_name(self) -> str:
        return self.name

    def get_category(self) -> str:
        return self.category

    def get_price(self) -> float:
        return self.price


class CartItem:
    def __init__(self, prod: Product, qty: int) -> None:
        self.product = prod
        self.quantity = qty

    def item_total(self) -> float:
        return self.product.get_price() * self.quantity

    def get_product(self) -> Product:
        return self.product


class Cart:
    def __init__(self) -> None:
        self.items: list[CartItem] = []
        self.original_total = 0.0
        self.current_total = 0.0
        self.loyalty_member = False
        self.payment_bank = ""

    def add_product(self, prod: Product, qty: int) -> None:
        item = CartItem(prod, qty)
        self.items.append(item)
        self.original_total += item.item_total()
        self.current_total += item.item_total()

    def get_original_total(self) -> float:
        return self.original_total

    def get_current_total(self) -> float:
        return self.current_total

    def apply_discount(self, discount: float) -> None:
        self.current_total -= discount
        if self.current_total < 0:
            self.current_total = 0

    def set_loyalty_member(self, member: bool) -> None:
        self.loyalty_member = member

    def is_loyalty_member(self) -> bool:
        return self.loyalty_member

    def set_payment_bank(self, bank: str) -> None:
        self.payment_bank = bank

    def get_payment_bank(self) -> str:
        return self.payment_bank

    def get_items(self) -> list[CartItem]:
        return self.items


class Coupon(ABC):
    def __init__(self) -> None:
        self.next: Coupon | None = None

    def set_next(self, nxt: "Coupon") -> None:
        self.next = nxt

    def get_next(self) -> "Coupon | None":
        return self.next

    def apply_discount(self, cart: Cart) -> None:
        if self.is_applicable(cart):
            discount = self.get_discount(cart)
            cart.apply_discount(discount)
            print(f"{self.name()} applied: {discount}")
            if not self.is_combinable():
                return
        if self.next is not None:
            self.next.apply_discount(cart)

    @abstractmethod
    def is_applicable(self, cart: Cart) -> bool:
        pass

    @abstractmethod
    def get_discount(self, cart: Cart) -> float:
        pass

    def is_combinable(self) -> bool:
        return True

    @abstractmethod
    def name(self) -> str:
        pass


class SeasonalOffer(Coupon):
    def __init__(self, pct: float, cat: str) -> None:
        super().__init__()
        self.percent = pct
        self.category = cat
        self.strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.PERCENT, self.percent, 0.0
        )

    def is_applicable(self, cart: Cart) -> bool:
        for item in cart.get_items():
            if item.get_product().get_category() == self.category:
                return True
        return False

    def get_discount(self, cart: Cart) -> float:
        subtotal = 0.0
        for item in cart.get_items():
            if item.get_product().get_category() == self.category:
                subtotal += item.item_total()
        assert self.strat is not None
        return self.strat.calculate(subtotal)

    def name(self) -> str:
        return f"Seasonal Offer {int(self.percent)}% off {self.category}"


class LoyaltyDiscount(Coupon):
    def __init__(self, pct: float) -> None:
        super().__init__()
        self.percent = pct
        self.strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.PERCENT, self.percent, 0.0
        )

    def is_applicable(self, cart: Cart) -> bool:
        return cart.is_loyalty_member()

    def get_discount(self, cart: Cart) -> float:
        assert self.strat is not None
        return self.strat.calculate(cart.get_current_total())

    def name(self) -> str:
        return f"Loyalty Discount {int(self.percent)}% off"


class BulkPurchaseDiscount(Coupon):
    def __init__(self, thr: float, off: float) -> None:
        super().__init__()
        self.threshold = thr
        self.flat_off = off
        self.strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.FLAT, self.flat_off, 0.0
        )

    def is_applicable(self, cart: Cart) -> bool:
        return cart.get_original_total() >= self.threshold

    def get_discount(self, cart: Cart) -> float:
        assert self.strat is not None
        return self.strat.calculate(cart.get_current_total())

    def name(self) -> str:
        return f"Bulk Purchase Rs {int(self.flat_off)} off over {int(self.threshold)}"


class BankingCoupon(Coupon):
    def __init__(self, bank: str, min_spend: float, percent: float, off_cap: float) -> None:
        super().__init__()
        self.bank = bank
        self.min_spend = min_spend
        self.percent = percent
        self.off_cap = off_cap
        self.strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.PERCENT_WITH_CAP, self.percent, self.off_cap
        )

    def is_applicable(self, cart: Cart) -> bool:
        return cart.get_payment_bank() == self.bank and cart.get_original_total() >= self.min_spend

    def get_discount(self, cart: Cart) -> float:
        assert self.strat is not None
        return self.strat.calculate(cart.get_current_total())

    def name(self) -> str:
        return f"{self.bank} Bank Rs {int(self.percent)} off upto {int(self.off_cap)}"


class CouponManager:
    _instance: "CouponManager | None" = None
    _init_lock = threading.Lock()

    def __init__(self) -> None:
        self.head: Coupon | None = None
        self.lock = threading.Lock()

    @classmethod
    def get_instance(cls) -> "CouponManager":
        if cls._instance is None:
            with cls._init_lock:
                if cls._instance is None:
                    cls._instance = CouponManager()
        return cls._instance

    def register_coupon(self, coupon: Coupon) -> None:
        with self.lock:
            if self.head is None:
                self.head = coupon
            else:
                cur = self.head
                while cur.get_next() is not None:
                    cur = cur.get_next()
                cur.set_next(coupon)

    def get_applicable(self, cart: Cart) -> list[str]:
        with self.lock:
            res: list[str] = []
            cur = self.head
            while cur is not None:
                if cur.is_applicable(cart):
                    res.append(cur.name())
                cur = cur.get_next()
            return res

    def apply_all(self, cart: Cart) -> float:
        with self.lock:
            if self.head is not None:
                self.head.apply_discount(cart)
            return cart.get_current_total()


if __name__ == "__main__":
    mgr = CouponManager.get_instance()
    mgr.register_coupon(SeasonalOffer(10, "Clothing"))
    mgr.register_coupon(LoyaltyDiscount(5))
    mgr.register_coupon(BulkPurchaseDiscount(1000, 100))
    mgr.register_coupon(BankingCoupon("ABC", 2000, 15, 500))

    p1 = Product("Winter Jacket", "Clothing", 1000)
    p2 = Product("Smartphone", "Electronics", 20000)
    p3 = Product("Jeans", "Clothing", 1000)
    p4 = Product("Headphones", "Electronics", 2000)

    cart = Cart()
    cart.add_product(p1, 1)
    cart.add_product(p2, 1)
    cart.add_product(p3, 2)
    cart.add_product(p4, 1)
    cart.set_loyalty_member(True)
    cart.set_payment_bank("ABC")

    print(f"Original Cart Total: {cart.get_original_total()} Rs")

    applicable = mgr.get_applicable(cart)
    print("Applicable Coupons:")
    for coupon_name in applicable:
        print(f" - {coupon_name}")

    final_total = mgr.apply_all(cart)
    print(f"Final Cart Total after discounts: {final_total} Rs")
