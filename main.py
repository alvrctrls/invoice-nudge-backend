import json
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

def save_data():
    clients_data = []
    for c in Client.all_clients:
        clients_data.append({"name": c.name, "email": c.email})

    services_data = []
    for s in Service.all_services:
        services_data.append({"name": s.name, "rate": s.rate})

    links_data = []
    for cs in ClientService.all_client_services:
        links_data.append({
            "client_email": cs.client.email,
            "service_name": cs.service.name
        })

    invoices_data = []
    for inv in Invoice.all_invoices:
        invoices_data.append({
            "client_email": inv.client.email,
            "amount": inv.amount,
            "status": inv.status
        })

    data = {
        "clients": clients_data,
        "services": services_data,
        "client_services": links_data,
        "invoices": invoices_data
    }

    with open("db.json", "w") as file:
        json.dump(data, file, indent=4)

def find_client_by_email(email):
    for c in Client.all_clients:
        if c.email == email:
            return c
    return None


def find_service_by_name(name):
    for s in Service.all_services:
        if s.name == name:
            return s
    return None


def load_data():
    try:
        with open("db.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return

    for c in data["clients"]:
        Client(c["name"], c["email"])

    for s in data["services"]:
        Service(s["name"], s["rate"])

    for cs in data["client_services"]:
        client = find_client_by_email(cs["client_email"])
        service = find_service_by_name(cs["service_name"])
        if client and service:
            ClientService(client, service)

    for inv in data["invoices"]:
        client = find_client_by_email(inv["client_email"])
        if client:
            if inv["status"] == "Draft":
                DraftInvoice(client, inv["amount"])
            elif inv["status"] == "Paid":
                PaidInvoice(client, inv["amount"])
            else:
                Invoice(client, inv["amount"], inv["status"])


def main():
    load_data()
    manager = InvoiceManager()

    while True:
        print("\nInvoiceNudge CLI\n")
        print("1. Add Client")
        print("2. Add Service")
        print("3. Link Service to Client")
        print("4. Create Invoice")
        print("5. Update Invoice Status")
        print("6. Filter Invoices by Stage")
        print("7. View Total Unpaid Balance")
        print("8. View Client Services")
        print("9. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Client name: ")
                email = input("Client email: ")
                Client(name, email)
                print(f"Client '{name}' created.")

            elif choice == "2":
                name = input("Service name: ")
                rate = float(input("Service rate: "))
                Service(name, rate)
                print(f"Service '{name}' created.")

            elif choice == "3":
                client = pick_client()
                service = pick_service()
                if client and service:
                    ClientService(client, service)
                    print(f"Linked '{service.name}' to '{client.name}'.")

            elif choice == "4":
                client = pick_client()
                if client:
                    amount = float(input("Invoice amount: "))
                    status = input("Status (Draft / Sent / Overdue / Paid): ").strip()
                    if status == "Draft":
                        DraftInvoice(client, amount)
                    elif status == "Paid":
                        PaidInvoice(client, amount)
                    else:
                        Invoice(client, amount, status)
                    print("Invoice created.")

            elif choice == "5":
                if not Invoice.all_invoices:
                    print("No invoices available.")
                    continue
                for i, inv in enumerate(Invoice.all_invoices, start=1):
                    print(f"{i}. {inv.client.name} - ${inv.amount} [{inv.status}]")
                idx = int(input("Select invoice number: ")) - 1
                new_status = input("New status (Draft / Sent / Overdue / Paid): ").strip()
                Invoice.all_invoices[idx].status = new_status
                print("Status updated.")

            elif choice == "6":
                stage = input("Stage to filter (Draft / Sent / Overdue / Paid): ").strip()
                matches = manager.filter_by_stage(stage)
                if not matches:
                    print(f"No invoices in '{stage}'.")
                for inv in matches:
                    print(f"- {inv.client.name}: ${inv.amount} [{inv.status}]")

            elif choice == "7":
                print(f"Total Unpaid Balance: ${manager.total_unpaid_balance()}")

            elif choice == "8":
                client = pick_client()
                if client:
                    services = client.services()
                    if not services:
                        print(f"{client.name} has no services linked.")
                    for s in services:
                        print(f"- {s.name} (${s.rate})")

            elif choice == "9":
                save_data()
                print("Goodbye, data saved")
                break

            else:
                print("Invalid option. Try 1-9.")

        except (ValueError, IndexError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()