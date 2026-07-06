from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import sessionmaker
from homework3 import Product, Category, Base

engine = create_engine('sqlite:///:memory:')

Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(bind=engine)


session.add_all([
    Category(name="Электроника", description="Гаджеты и устройства"),
    Category(name="Книги", description="Печатные книги и электронные книги"),
    Category(name="Одежда", description="Одежда для мужчин и женщин")
                 ])

session.commit()


electronics = session.scalar(
    select(Category).where(Category.name == "Электроника"))

books = session.scalar(
    select(Category).where(Category.name == "Книги"))

clothes = session.scalar(
    select(Category).where(Category.name == "Одежда"))


session.add_all([
    Product(name="Смартфон", price=299.99, in_stock=True, category=electronics),
    Product(name="Ноутбук", price=499.99, in_stock=True, category=electronics),
    Product(name="Научно-фантастический роман", price=15.99, in_stock=True, category=books),
    Product(name="Джинсы", price=40.50, in_stock=True, category=clothes),
    Product(name="Футболка", price=20.00, in_stock=True, category=clothes)
                 ])

session.commit()

categories = session.scalars(select(Category)).all()


for category in categories:
    print(f"\nCategory: {category.name}")
    for product in category.products:
        print(product.name, product.price)


smartphone = session.scalar(select(Product).where(Product.name == "Смартфон"))
smartphone.price = 349.99
session.commit()
print(f"\n{smartphone.price}\n")


product_counts_in_category = session.execute(select(Category.name, func.count(Product.id)).join(Product).group_by(Category.name)).all()



for category_name, category_counts in product_counts_in_category:
    print(f"Category: {category_name} - {category_counts} products")



more_then_one_product = (session.execute(select(
    Category.name, func.count(Product.id))
                                        .join(Product)
                                        .group_by(Category.name)
                                        .having(func.count(Product.id) > 1)).all())


print()
for cat, counts in more_then_one_product:
    print(cat, counts)