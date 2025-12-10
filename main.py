from dataclasses import dataclass


@dataclass
class Product:
    """
    Продукт с названием и ценой
    """
    name: str
    price: float

    def __str__(self):
        price_str = int(self.price) if self.price.is_integer() else self.price
        return f"{self.name} - {price_str}"
    
    @staticmethod
    def from_string(line: str): #Product
        """
        Из строки (name - price) > Product(name, price) 
        """
        try:
            if '—' in line:
                separator = '—'
            elif '-' in line:
                separator = '-'
            else:
                return None
            name, price = line.rsplit(separator, 1)
            return Product(name=name.strip(), price=float(price))
        except ValueError:
            return None
        

product1 = Product("Salt", 2)
product2 = "Salt - 2"
print(product1)
print(Product.from_string(product2))