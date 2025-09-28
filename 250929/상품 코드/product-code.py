class Product:
    def __init__ (self, name = 'codetree', code = 50):
        self.name = name
        self.code = code

a, b = input().split()
product1 = Product(a, int(b))
product2 = Product()

print(f"product {product2.code} is {product2.name}")
print(f"product {product1.code} is {product1.name}")