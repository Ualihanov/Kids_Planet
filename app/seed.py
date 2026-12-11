import argparse

from sqlalchemy import select

from app.database import Base, Session, engine
from app.models import Cart, Category, Product, PromoCode, User
from app.schemas import Register
from app.security import hasher


CATALOG = [
    ("Дамытушы ойыншықтар", "Развивающие игрушки", "rings", "Кемпірқосақ пирамидасы", "Пирамидка «Радуга»",
     "Ағаш сақиналарды өлшемі мен түсіне қарай жинауға арналған жиынтық.", "Деревянные кольца для сортировки по цвету и размеру.", 5490, 1),

    ("Жұмсақ ойыншықтар", "Мягкие игрушки", "bear", "Қонжық Тедди", "Медвежонок Тедди",
     "Қызыл банты бар жұмсақ қонжық. Биіктігі 28 см.", "Мягкий медвежонок с красным бантом. Высота 28 см.", 6490, 3),

    ("Конструкторлар", "Конструкторы", "blocks", "Түрлі түсті құрылыс", "Цветная стройка",
     "Қалалар мен үйлер құрастыруға арналған түрлі пішіндегі ағаш бөлшектер.", "Деревянные детали разных форм для строительства домов и городов.", 8990, 3),

    ("Ойыншық машиналар", "Игрушечные машины", "truck", "Сары жүк көлігі", "Жёлтый самосвал",
     "Көтерілетін шанағы бар, құммен ойнауға ыңғайлы жүк көлігі.", "Самосвал с подвижным кузовом для игры в песочнице.", 4790, 3),

    ("Қуыршақтар", "Куклы", "doll", "Айша қуыршағы", "Кукла Айша",
     "Күлгін көйлек киген, өрілген шашы бар мата қуыршақ.", "Текстильная кукла с косичками в сиреневом платье.", 7290, 3),

    ("Үстел ойындары", "Настольные игры", "game", "Шытырман жол", "Тропа приключений",
     "Түрлі түсті фишкалары бар, отбасыға арналған үстел ойыны.", "Семейная настольная игра с разноцветными фишками.", 8490, 6),

    ("Радиомен басқарылатын", "Радиоуправляемые игрушки", "rc", "Көк жол талғамайтын көлік", "Синий внедорожник",
     "Қашықтан басқару пульті және ірі дөңгелектері бар көлік.", "Машинка с пультом управления и крупными колёсами.", 15990, 6),

    ("Сәбилерге арналған", "Игрушки для малышей", "rattle", "Алғашқы сылдырмақтар", "Первые погремушки",
     "Сәби қолына ыңғайлы, әртүрлі пішіндегі сылдырмақтар жиынтығы.", "Набор погремушек разных форм, удобных для маленьких рук.", 3990, 0),
]


def init_db():
    Base.metadata.create_all(engine)

    with Session.begin() as db:
        if db.scalar(select(Category.id).limit(1)):
            return

        for i, (category, category_ru, image, name, name_ru,
                description, description_ru, price, age) in enumerate(CATALOG):

            group = Category(name=category, name_ru=category_ru)
            db.add(group)
            db.flush()

            db.add(Product(
                category_id=group.id,
                name=name,
                name_ru=name_ru,
                description=description,
                description_ru=description_ru,
                image=f"/static/images/{image}.webp",
                price=price,
                old_price=price + 1500 if i % 3 == 0 else None,
                min_age=age,
                stock=16 + i,
                popular=i in (0, 1, 2, 3)
            ))

            db.add(Product(
                category_id=group.id,
                name=f"{name} · шағын нұсқа",
                name_ru=f"{name_ru} · мини",
                description=f"{description} Шағын нұсқа.",
                description_ru=f"{description_ru} Мини-версия.",
                image=f"/static/images/{image}.webp",
                price=price - 1000,
                min_age=age,
                stock=10
            ))

        db.add(PromoCode(code="PLANET10", percent=10))


def create_admin(data):
    init_db()

    with Session.begin() as db:
        if db.scalar(select(User).where(User.email == data.email.lower())):
            raise ValueError("This email already belongs to a user")

        user = User(
            email=data.email.lower(),
            name=data.name,
            password_hash=hasher.hash(data.password),
            role="admin"
        )

        db.add(user)
        db.flush()
        db.add(Cart(user_id=user.id))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("email")
    parser.add_argument("--name", default="Kids Planet Admin")

    args = parser.parse_args()

    password = input("Admin password (visible): ")

    create_admin(Register(
        email=args.email,
        name=args.name,
        password=password
    ))

    print("Admin created.")