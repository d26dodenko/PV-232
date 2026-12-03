from dataclasses import dataclass

MAX_COPIES = 9


@dataclass(frozen=True)
class Book:
    sku: str
    title: str
    author: str
    price: int  # Рубли за один печатный экземпляр.


BOOKS = {
    book.sku: book
    for book in (
        Book("quiet-water", "Дом у тихой воды", "Анна Ветрова", 640),
        Book("september", "Письма из сентября", "Михаил Лист", 480),
        Book("rain-city", "Город после дождя", "Анна Ветрова", 590),
        Book("atlas", "Атлас забытых дорог", "Михаил Лист", 850),
        Book("lighthouse", "Пока горит маяк", "Михаил Лист", 720),
        Book("roof-garden", "Сад на крыше", "Анна Ветрова", 560),
    )
}


def search_books(query):
    words = query.casefold().split()
    return [
        book
        for book in BOOKS.values()
        if all(word in f"{book.title} {book.author}".casefold() for word in words)
    ]


def add_copies(current, raw_quantity):
    quantity = str(raw_quantity).strip()
    if quantity not in {str(n) for n in range(1, MAX_COPIES + 1)}:
        raise ValueError(f"Количество должно быть целым числом от 1 до {MAX_COPIES}.")
    new_quantity = current + int(quantity)
    if new_quantity > MAX_COPIES:
        raise ValueError(f"В корзине может быть до {MAX_COPIES} экземпляров одной книги.")
    return new_quantity
