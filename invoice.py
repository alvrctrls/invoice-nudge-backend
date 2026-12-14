class Invoice:
    all_invoices = []
    valid_status = ["Draft", "Sent", "Overdue", "Paid"]

    def __init__(self, client, amount, status="Draft"):
        self.client = client
        self.amount = amount
        self.status = status
        client.add_invoice(self)
        Invoice.all_invoices.append(self)

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Amount must be a positive number.")
        self.__amount = value

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        if value not in Invoice.VALID_STATUSES:
            raise ValueError("Status must be Draft, Sent, Overdue, or Paid.")
        self.__status = value