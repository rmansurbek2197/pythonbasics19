class Notification:
    def __init__(self, title, content):
        self.title = title
        self.content = content

class EmailNotification(Notification):
    def __init__(self, title, content, recipient):
        super().__init__(title, content)
        self.recipient = recipient

    def send(self):
        print(f"Email sent to {self.recipient} with title {self.title} and content {self.content}")

class SMSNotification(Notification):
    def __init__(self, title, content, phone_number):
        super().__init__(title, content)
        self.phone_number = phone_number

    def send(self):
        print(f"Sms sent to {self.phone_number} with title {self.title} and content {self.content}")

class PushNotification(Notification):
    def __init__(self, title, content, device_token):
        super().__init__(title, content)
        self.device_token = device_token

    def send(self):
        print(f"Push notification sent to {self.device_token} with title {self.title} and content {self.content}")

class NotificationSystem:
    def __init__(self):
        self.notifications = []

    def add_notification(self, notification):
        self.notifications.append(notification)

    def send_notifications(self):
        for notification in self.notifications:
            notification.send()

notification_system = NotificationSystem()
email_notification = EmailNotification("Hello", "This is an email notification", "example@example.com")
sms_notification = SMSNotification("Hello", "This is an sms notification", "+1234567890")
push_notification = PushNotification("Hello", "This is a push notification", "device_token")

notification_system.add_notification(email_notification)
notification_system.add_notification(sms_notification)
notification_system.add_notification(push_notification)

notification_system.send_notifications()

class User:
    def __init__(self, name, email, phone_number, device_token):
        self.name = name
        self.email = email
        self.phone_number = phone_number
        self.device_token = device_token

    def send_email(self, title, content):
        email_notification = EmailNotification(title, content, self.email)
        email_notification.send()

    def send_sms(self, title, content):
        sms_notification = SMSNotification(title, content, self.phone_number)
        sms_notification.send()

    def send_push(self, title, content):
        push_notification = PushNotification(title, content, self.device_token)
        push_notification.send()

user = User("John Doe", "example@example.com", "+1234567890", "device_token")
user.send_email("Hello", "This is an email notification")
user.send_sms("Hello", "This is an sms notification")
user.send_push("Hello", "This is a push notification")