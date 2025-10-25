import stripe
from django.conf import settings

stripe.api_key = settings.STRIPE_SECRET_KEY

def crear_pago(pedido):
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {'name': pedido.producto.nombre},
                    'unit_amount': int(pedido.total * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url='http://127.0.0.1:8000/pago_exitoso/',
            cancel_url='http://127.0.0.1:8000/pago_cancelado/',
        )
        return session.url
    except Exception as e:
        print("Error creando pago:", e)
        return None
