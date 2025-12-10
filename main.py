from dataclasses import dataclass
from pathlib import Path


LISTS_DIR = Path("lists")


@dataclass
class Product:
    """
    Продукт с названием и ценой\n
    -> name, price -> Product(name, price)\n
    Product -> name - price 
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
    """
    Чтение и запись продуктов из/в файл/а\n
    -> file_path -> validate -> read|save
    """
    def __init__(self, file_path: Path):
        self.file_path = LISTS_DIR / file_path if len(file_path.parts) == 1 else file_path 
        self._validate_file()

    def _validate_file(self):
        """
        Проверка на расширение
        """
        if self.file_path.suffix not in {'.txt', '.md'}:
            raise ValueError("Разрешены только .txt и .md файлы")
        

    def read_all(self): #list(Product)
        """
        Чтение файла\n
        -> list(products(Product,...))
        """
        if not self.file_path.exists():
            return []
            
        products = []
        with self.file_path.open('r', encoding='utf-8') as text:
            for line in text:
                if product := Product.from_string(line): #моржовый оператор - product = Product.from_string(line) & if product: 
                        products.append(product)
            return products


    def save_all(self, products):
        """
        Сохранение продуктов\n
        -> products -> file 
        """
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open('w', encoding='utf-8') as f:
            for product in products:
                f.write(f"{product}\n")


class ProductService:
    """
    Осуществление программы\n
    -> filename -> init object WorkWithFile(filename), products\n 
    -> list_products | add_product | edit_product | get_total
    """
    def __init__(self, filename: str):
        self.file_worker = WorkWithFile(Path(filename))
        self.products = self.file_worker.read_all()

    def list_products(self):
        """
        Print products <- class_object 
        """
        if not self.products:
            print("Список пуст.")
            return
        print(f"\n Продукты ({len(self.products)} шт.):\n")
        for idx, product in enumerate(self.products, 1):
            print(f"{idx}. {product}")
        print()


    def add_product(self):
        """
        Add product with console input 
        """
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


    def edit_product(self):
        """
        Edit product with console input 
        """
        self.list_products()
        if not self.products:
            return
        
        try:
            idx = int(input("\n Номер для изменения: ")) - 1
            if 0 <= idx < len(self.products):
                current_product = self.products[idx]
                new_name = input(f"Новое название ({current_product.name}): ").strip() or current_product.name
                new_price_str = input(f"Новая цена ({current_product.price}): ").strip()
                new_price = float(new_price_str) if new_price_str else current_product.price

                self.products[idx] = Product(new_name, new_price)
                self.file_worker.save_all(self.products)
                print("Товар обновлен!")
        except ValueError as e:
            print(f"Ошибка ввода: {e}")


    def delete_product(self):
        """
        Delete product with console input 
        """
        self.list_products()
        if not self.products:
            return
        
        try:
            idx = int(input("\nНомер для удаления: ")) - 1
            if 0 <= idx < len(self.products):
                removed = self.products.pop(idx)
                self.file_worker.save_all(self.products)
                print(f"Удалено:  {removed.name}")
            else:
                print("Неверный номер")
        except ValueError:
            print("Ошибка ввода") 


    def get_total(self):
        """
        Get total products price <- object products <- input file_name
        """
        total = sum(product.price for product in self.products)
        final_total = int(total) if total.is_integer() else total
        print(f"\n Общая сумма продуктов: {final_total}\n")


def run():
    """
    Запуск программы\n
    Интерфейс c выборо действий и вводом данных
    """
    print("\n|----------------------------------------|")
    print("|             Список товаров             |")
    print("|----------------------------------------|\n")
    print("Введите название/путь файла или (нажмите оставьте пустым для выбора файла products.txt): ")


    filename = input("> ").strip()
    if not filename:
        filename = "products.txt"


    try:
        service = ProductService(filename)
        print(f"Загружен файл: {filename}")
    except Exception as e:
        print(f"Ошибка файла: {e}")
        return       
    
    counter = 0
    while True:
        counter += 1
        print(f"\n Действие #{counter} | Файл: {filename}")
        print("1 Добавить | 2 Изменить | 3 Удалить")
        print("4 Список   | 5 Сумма    | 0 Выход")

        choice = input("> ")

        if choice == '1':
            service.add_product()
        elif choice == '2':
            service.edit_product()
        elif choice == '3':
            service.delete_product()
        elif choice == '4':
            service.list_products()
        elif choice == '5':
            service.get_total()
        elif choice == '0':
            print("Пока!")
            break
        else:
            print("Выберите 0-5")


if __name__ == "__main__":
    run()
