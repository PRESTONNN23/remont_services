from app.models import User, Request, StatusEnum
users = [
    User(name="dispatcher1", password="123", role="dispatcher"),
    User(name="master1", password="123", role="master"),
    User(name="master2", password="123", role="master"),
]

requests = [
    Request(clientName="Иван", phone="111", address="ул. Ленина, 1", problemText="Не работает кран"),
    Request(clientName="Петр", phone="222", address="ул. Пушкина, 2", problemText="Течь в трубах"),
]