class SpamEmailDetector:
    def __init__(self):
        self.spam_words = ["buy", "cheap", "discount", "free", "offer", "promotion", "sale"]
        self.spam_emails = []

    def train(self, emails):
        for email in emails:
            if any(word in email.lower() for word in self.spam_words):
                self.spam_emails.append(email)

    def detect(self, email):
        if any(word in email.lower() for word in self.spam_words):
            return True
        return False

    def get_spam_emails(self):
        return self.spam_emails

class Email:
    def __init__(self, subject, body):
        self.subject = subject
        self.body = body

    def __str__(self):
        return f"Subject: {self.subject}\nBody: {self.body}"

emails = [
    Email("Buy now and get 10% off", "This is a spam email"),
    Email("Hello, how are you?", "This is a normal email"),
    Email("Discount offer, buy now", "This is a spam email")
]

detector = SpamEmailDetector()
detector.train([str(email) for email in emails])

print(detector.get_spam_emails())

new_email = Email("New offer, buy now and get 20% off", "This is a new spam email")
print(detector.detect(str(new_email)))

detector.train([str(new_email)])
print(detector.get_spam_emails())