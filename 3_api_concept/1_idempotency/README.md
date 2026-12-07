## Question
![](/assets/q_idempotency.png)
## Response Section
- idempotency เป็นคุณสมบัติที่เมื่อมีการส่ง request เดิมซ้ำหลายครั้งจะทำการเช็ค idempotency ว่าเคยส่งมารึยังถ้ามี key นี้เคยส่งมาแล้วก็จะให้ เกิดผลลัพท์เหมือนเดิม เพื่อป้องการสร้างข้อมูลซ้ำ 

```python

from uuid import uuid4

class OrderService:

    def __init__(self):
        self.idempotency_store = {}

    def create_order(
        self,
        idempotency_key: str,
        product_id: int,
        quantity: int,
    ) -> dict:
        if idempotency_key in self.idempotency_store:
            return self.idempotency_store[idempotency_key]
        
        response = {
            "order_id": str(uuid4()),
            "product_id": product_id,
            "quantity": quantity,
            "status": "success"
        }

        self.idempotency_store[idempotency_key] = response

        return response
        

```

