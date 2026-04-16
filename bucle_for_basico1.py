# ============================================================
#               BUCLES FOR BÁSICO - EJERCICIOS
# ============================================================


# ------------------------------------------------------------
# 1. BÁSICO: Imprime todos los números enteros del 0 al 100
# ------------------------------------------------------------
print("=" * 50)
print("1. BÁSICO: Números del 0 al 100")
print("=" * 50)

for numero in range(0, 101):
    print(numero)


# ------------------------------------------------------------
# 2. MÚLTIPLES DE 2: Imprime múltiplos de 2 entre 2 y 500
# ------------------------------------------------------------
print("\n" + "=" * 50)
print("2. MÚLTIPLES DE 2: Múltiplos de 2 entre 2 y 500")
print("=" * 50)

for numero in range(2, 501, 2):
    print(numero)


# ------------------------------------------------------------
# 3. CONTANDO VANILLA ICE: Números del 1 al 100
#    - Divisible por 10 → "baby"
#    - Divisible por 5  → "ice ice"
#    - De lo contrario  → el número
# ------------------------------------------------------------
print("\n" + "=" * 50)
print("3. CONTANDO VANILLA ICE: Números del 1 al 100")
print("=" * 50)

for numero in range(1, 101):
    if numero % 10 == 0:
        print("baby")
    elif numero % 5 == 0:
        print("ice ice")
    else:
        print(numero)


# ------------------------------------------------------------
# 4. WOW. NÚMERO GIGANTE A LA VISTA:
#    Suma los números pares del 0 al 500,000
# ------------------------------------------------------------
print("\n" + "=" * 50)
print("4. WOW. NÚMERO GIGANTE A LA VISTA")
print("=" * 50)

suma_total = 0

for numero in range(0, 500_001, 2):
    suma_total += numero

print(f"La suma de todos los números pares del 0 al 500,000 es: {suma_total:,}")


# ------------------------------------------------------------
# 5. REGRÉSAME AL 3:
#    Imprime números positivos desde 2024, de 3 en 3 (regresiva)
# ------------------------------------------------------------
print("\n" + "=" * 50)
print("5. REGRÉSAME AL 3: Cuenta regresiva desde 2024 de 3 en 3")
print("=" * 50)

for numero in range(2024, 0, -3):
    print(numero)


# ------------------------------------------------------------
# 6. CONTADOR DINÁMICO:
#    Imprime múltiplos de `multiplo` entre numInicial y numFinal
# ------------------------------------------------------------
print("\n" + "=" * 50)
print("6. CONTADOR DINÁMICO")
print("=" * 50)

numInicial = 3
numFinal   = 10
multiplo   = 2

print(f"numInicial = {numInicial}, numFinal = {numFinal}, multiplo = {multiplo}")
print(f"Múltiplos de {multiplo} entre {numInicial} y {numFinal}:")

for numero in range(numInicial, numFinal + 1):
    if numero % multiplo == 0:
        print(numero)