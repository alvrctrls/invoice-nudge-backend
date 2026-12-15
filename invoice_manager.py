from invoice import Invoice


class InvoiceManager:
    def filter_by_stage(self, stage):
        if stage not in Invoice.valid_status:
            raise ValueError("Invalid stage. Choose Draft, Sent, Overdue, or Paid.")

        result = []
        for inv in Invoice.all_invoices:
            if inv.status == stage:
                result.append(inv)
        return result

    def total_unpaid_balance(self):
        total = 0
        for inv in Invoice.all_invoices:
            if inv.status != "Paid":
                total += inv.amount
        return total   