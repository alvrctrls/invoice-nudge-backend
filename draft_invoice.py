from invoice import Invoice


class DraftInvoice(Invoice):
    def __init__(self, client, amount):
        super().__init__(client, amount, status="Draft")

    def send(self):
        self.status = "Sent"