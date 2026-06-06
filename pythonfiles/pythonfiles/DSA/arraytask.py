import numpy as np

class Ticket:
    def __init__(self, id, issue, date):
        self.id = id
        self.issue = issue
        self.date = date
    
    def show_details(self):
        print(f"Ticket[{self.id}]: {self.issue} ({self.date})")

#  Create initial list
ticket_list = [
    Ticket(101, "Network Down", "2023-10-01"),
    Ticket(102, "Password Reset", "2023-10-02")
]

 #Convert list to NumPy Array
ticket_array = np.array(ticket_list)


 #np.append creates a NEW array
new_ticket = Ticket(103, "Hardware Failure", "2023-10-03")
ticket_array = np.append(ticket_array, new_ticket)

for t in ticket_array:
    t.show_details()


# Removes the ticket at index 1 (ID 102)
# ticket_array = np.delete(ticket_array, 1)
ticket_array.pop(0)

for t in ticket_array:
    t.show_details()
