# reports.py

def report_sales_simple(bookings):
    single_tickets = 0
    family_tickets = 0
    total_revenue = 0

    for b in bookings:
        if b["type"] == "single":
            single_tickets += 1
            total_revenue += 100
        elif b["type"] == "family":
            count = len(b["seats"])
            family_tickets += count
            total_revenue += int(count * 100 * 0.8)

    print("Individual Tickets:", single_tickets)
    print("Family Tickets:", family_tickets)
    print("Total Tickets:", single_tickets + family_tickets)
    print("Total Revenue:", total_revenue)
    