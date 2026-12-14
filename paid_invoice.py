from invoice import Invoice


class PaidInvoice(Invoice):
    def __init__(self, client, amount):
        super().__init__(client, amount, status="Paid")

    @property
    def status(self):
        return "Paid"

    @status.setter
    def status(self, value):
        if value != "Paid":
            raise ValueError("A paid invoice cannot revert to Draft or change status.")