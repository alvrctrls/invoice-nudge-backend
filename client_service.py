class ClientService:
    all_client_services = []

    def __init__(self, client, service):
        self.client = client
        self.service = service
        client.add_client_service(self)
        service.add_client_service(self)
        ClientService.all_client_services.append(self)