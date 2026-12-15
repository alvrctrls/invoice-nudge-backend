from client import Client
from invoice import Invoice
from draft_invoice import DraftInvoice
from paid_invoice import PaidInvoice
from service import Service
from client_service import ClientService
from invoice_manager import InvoiceManager


def pick_client():
    if not Client.all_clients:
        print("No clients yet. Create a client first.")
        return None
    for i, c in enumerate(Client.all_clients, start=1):
        print(f"{i}. {c.name} ({c.email})")
    choice = int(input("Select client number: ")) - 1
    return Client.all_clients[choice]


def pick_service():
    if not Service.all_services:
        print("No services yet. Create a service first.")
        return None
    for i, s in enumerate(Service.all_services, start=1):
        print(f"{i}. {s.name} (${s.rate})")
    choice = int(input("Select service number: ")) - 1
    return Service.all_services[choice]


