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
        self.file_path = file_path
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


class ProductService:
    def __init__(self, filename: str):
        self.file_worker = WorkWithFile(Path(filename))
        self.products = self.file_worker.read_all()

    def list_products(self):
        if not self.products:
            print("Список пуст.")
            return
        print(f"\n Продукты ({len(self.products)} шт.):\n")
        for idx, product in enumerate(self.products, 1):
            print(f"{idx}. {product}")
        print()


    def add_product(self):
        print("Добавление продукта")
        name = input("Название: ").strip()
        if not name:
            print("Название не может быть пустым")
            return
        try:
            price = float(input("Цена: ").strip())
            if price <= 0:
                raise ValueError("Цена должна быть положительной")
            self.products.append(Product(name, price))
            self.file_worker.save_all(self.products)
            print(f"Добавлено: {Product(name, price)}")
        except ValueError as e:
            print(f"Ошибка: {e}")


    def get_total(self):
        total = sum(product.price for product in self.products)
        final_total = int(total) if total.is_integer() else total
        print(f"\n Общая сумма продуктов: {final_total}\n")


my_list = ProductService(r"products.txt")
my_list.list_products()
#my_list.add_product()
my_list.get_total()