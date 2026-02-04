class Notification:
    def send(self, message: str):
        raise NotImplementedError


class EmailNotification(Notification):
    def send(self, message: str):
        return f"📧 Email yuborildi: {message}"


class SMSNotification(Notification):
    def send(self, message: str):
        return f"📱 SMS yuborildi: {message}"


notifications = [
    EmailNotification(),
    SMSNotification()
]

for n in notifications:
    print(n.send("Salom"))
