from dataclasses import dataclass
from pathlib import Path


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
        

class WorkWithFile:
    def __init__(self, file_path: Path):
        self.file_path = Path(file_path)
        self._validate_file()

    def _validate_file(self):
        if self.file_path.suffix not in {'.txt', '.md'}:
            raise ValueError("Разрешены только .txt и .md файлы")
        

    def read_all(self): #list(Product)
        if not self.file_path.exists():
            return []
            
        products = []
        with self.file_path.open('r', encoding='utf-8') as text:
            for line in text:
                if product := Product.from_string(line): #моржовый оператор - product = Product.from_string(line) & if product: 
                        products.append(product)
            return products


    def save_all(self, products):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open('w', encoding='utf-8') as f:
            for product in products:
                f.write(f"{product}\n")


file1 = WorkWithFile(r"C:\Users\Blade\Desktop\Alif\Product\products.txt")
print(file1.read_all())

file2 = WorkWithFile("product.txt")

products = [
    Product("Соль", 2),
    Product("Сода", 10)
]

file2.save_all(products)
print(file2.read_all()) 