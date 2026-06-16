from pydantic import BaseModel

class Order(BaseModel):
    AmazonOrderId: str
    SellerOrderId: str
    PurchaseDate: str
    LastUpdateDate: str
    OrderStatus: str
    FulfillmentChannel: str
    SalesChannel: str
    OrderChannel: str
    ShipServiceLevel: str