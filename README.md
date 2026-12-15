# InvoiceNudge (OOP Backend)
A command-line invoice tracking backend built with Python Object-Oriented Programming. Freelancers and small businesses can manage clients, link services, track invoice stages (`Draft`, `Sent`, `Overdue`, `Paid`), calculate unpaid balances, and export records to `db.json`.

# Design to show relationship

![Invoice OOP Diagram](invoiceoop.png)

## OOP Concepts:

* **Encapsulation:** Private `__amount` and `__status` attributes on `Invoice` protected by `@property` getters and setters.
* **One-to-Many Relationship:** A `Client` owns many `Invoice` records (`client._invoices`), while each `Invoice` holds a reference to its `client`.
* **Many-to-Many Relationship:** `Client` and `Service` connect through the `ClientService` bridge class as a single source of truth.
* **Inheritance & Polymorphism:** `DraftInvoice` and `PaidInvoice` inherit from `Invoice` using `super().__init__()`. `PaidInvoice` overrides `@status.setter` to prevent reverting a paid invoice back to `Draft`.


## Project Structure

```text
invoice-nudge-backend/
├── client.py           # Client model
├── invoice.py          # Parent Invoice model with encapsulated properties
├── draft_invoice.py    # DraftInvoice child class
├── paid_invoice.py     # PaidInvoice child class
├── service.py          # Service model
├── client_service.py   # Bridge class linking Client and Service
├── invoice_manager.py  # Filters invoices by stage and sums unpaid balances
├── main.py             # CLI entry point and JSON export
├── image.png           # Excalidraw architecture diagram
└── README.md           # Project documentation