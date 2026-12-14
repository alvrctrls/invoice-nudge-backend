class Service:
    all_services = []

    def __init__(self, name, rate):
        self.name = name
        self.rate = rate
        self._client_services = []
        Service.all_services.append(self)

    