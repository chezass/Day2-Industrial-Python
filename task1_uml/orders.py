from dataclasses import dataclass, field
from decimal import Decimal

# Decimal, а не float, чтобы не было ошибок округления дденежных средств
@dataclass(frozen=True)
class Product:
    product_id: int
    name: str
    unit_price: Decimal

    def __post_init__(self) -> None:
        if self.product_id <= 0:
            raise ValueError("product_id должен быть положительным")
        if not self.name.strip():
            raise ValueError("Название товара не должно быть пустым")
        if self.unit_price < 0:
            raise ValueError("Цена не может быть отрицательной")

# frozen=True - товар и позиция не меняются местами после создания
@dataclass(frozen=True)
class OrderItem:
    product: Product
    quantity: int

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise ValueError("Количество должно быть положительным")

    @property
    def line_total(self) -> Decimal:
        return self.product.unit_price * self.quantity

@dataclass
class Order:
    order_id: int
    # default_factory=list, чтобы у каждого заказа был свой список items
    items: list[OrderItem] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.order_id <= 0:
            raise ValueError("order_id должен быть положительным")

    def add_item(self, item: OrderItem) -> None:
        self.items.append(item)

    @property
    def total(self) -> Decimal:
        return sum((item.line_total for item in self.items), start=Decimal("0"))
