class Service:
    all_services = []

    def __init__(self, name, rate):
        self.name = name
        self.rate = rate
        self._client_services = []
        Service.all_services.append(self)

    def add_client_service(self, client_service):
        self._client_services.append(client_service)

    def clients(self):
        result = []
        for cs in self._client_services:
            result.append(cs.client)
        return result