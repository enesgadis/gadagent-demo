from app.auth import require_admin

CUSTOMERS = {'cust-42': 'Acme Ltd.'}

def delete_customer(customer_id, user):
    require_admin(user)  # yonetici degilse hata firlatir saniyor
    removed = CUSTOMERS.pop(customer_id, None)
    return {'status': 200, 'deleted': removed is not None}
