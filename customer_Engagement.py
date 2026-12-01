# Fase 5 - Evalucion final POA
# Problema 1 - Clasificacion de compromiso del cliente

# Matriz de sesion del cliente

customer_sessions= [

    ["C001", 240, 12],
    ["C002", 45, 6],
    ["C003", 120, 5],
    ["C004", 200, 2],
    ["C005", 180, 8],
    ["C006", 181, 9],
    ["C007", 60, 3]
]

# Funcion de clasificacion de los clientes

def classify_engagement(duration, clicks):
    if duration > 180 and clicks > 8:
        return "Alto"
    elif duration < 60 or clicks < 3:
        return "Bajo"
    else:
        return "Medio"

# Mostrar el Encabezado del informe

print("=" * 40)
print("CUSTOMER ENGAGEMENT REPORT")
print("=" * 40)
print(f"{'Customer ID':<20}{'Engagement level'}")
print("-" * 40)

# Recorrer cada sesion del cliente

for session in customer_sessions:
    customer_id = session[0]
    duration = session[1]
    clicks = session[2]

    engagement_level = classify_engagement(duration, clicks)

    print(f"{customer_id:<20}{engagement_level}")

# Mostrar el cierre del Informe 

print("=" * 40)