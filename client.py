class Client:
    all_clients = []

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self._invoices = []
        self._client_services = []
        Client.all_clients.append(self)

    @property
    def invoices(self):
        return self._invoices

    def add_invoice(self, invoice):
        self._invoices.append(invoice)

    def add_client_service(self, client_service):
        self._client_services.append(client_service)

    def services(self):
        result = []
        for cs in self._client_services:
            result.append(cs.service)
        return result