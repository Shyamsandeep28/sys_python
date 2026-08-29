class EmailNotification:
    def send(self, message):
        print(f"Sending Email: {message}")


class SMSNotification:
    def send(self, message):
        print(f"Sending SMS: {message}")


class PushNotification:
    def send(self, message):
        print(f"Sending Push Notification: {message}")


class NotificationFactory:

    @staticmethod
    def create_notification(notification_type):

        if notification_type == "email":
            return EmailNotification()

        elif notification_type == "sms":
            return SMSNotification()

        elif notification_type == "push":
            return PushNotification()

        else:
            return None


notification_type = input("Enter notification type (email/sms/push): ")

notification = NotificationFactory.create_notification(notification_type)

if notification:
    notification.send("Your order has been shipped!")
else:
    print("Invalid notification type")