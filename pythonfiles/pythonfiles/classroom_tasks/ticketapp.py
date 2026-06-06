#Ticket class
import sys
 
 
class Ticket:
    def __init__(self, id, issue, date):
        self.id = id
        self.issue = issue
        self.date = date
   
    def showDetails(self):
        print(f"Ticket ID: {self.id}")
        print(f"Issue: {self.issue}")
        print(f"Date: {self.date}")
   
#TicketDAO class
class TicketDAO:
    def __init__(self):
        self.tickets = []
   
    def addTicket(self, ticket):
        self.tickets.append(ticket)
   
    def getAllTickets(self):
        return self.tickets
   
    def getTicketById(self, id):
        for ticket in self.tickets:
            if ticket.id == id:
                return ticket
        return None
 
#TicketUI class
class TicketUI:
    def __init__(self, ticketDAO):
        self.ticketDAO = ticketDAO
   
    def displayMenu(self):
        print("1. Add Ticket")
        print("2. View All Tickets")
        print("3. View Ticket by ID")
        print("4. Exit")
   
    def addTicket(self):
        id = input("Enter Ticket ID: ")
        issue = input("Enter Issue: ")
        date = input("Enter Date: ")
        ticket = Ticket(id, issue, date)
        self.ticketDAO.addTicket(ticket)
        print("Ticket added successfully!")
   
    def viewAllTickets(self):
        tickets = self.ticketDAO.getAllTickets()
        for ticket in tickets:
            ticket.showDetails()
            print("--------------------")
   
    def viewTicketById(self):
        id = input("Enter Ticket ID: ")
        ticket = self.ticketDAO.getTicketById(id)
        if ticket:
            ticket.showDetails()
        else:
            print("Ticket not found!")  
 
 
# ui=TicketUI(TicketDAO())
# ui.addTicket()
# ui.viewAllTickets()
# ui.viewTicketById()
 
# def main():
#     ticketDAO = TicketDAO()
#     ticketUI = TicketUI(ticketDAO)
   
#     while True:
#         ticketUI.displayMenu()
#         choice = input("Enter your choice: ")
       
#         if choice == '1':
#             ticketUI.addTicket()
#         elif choice == '2':
#             ticketUI.viewAllTickets()
#         elif choice == '3':
#             ticketUI.viewTicketById()
#         elif choice == '4':
#             print("Exiting...")
#             return 0
#             #break
#         else:
#             print("Invalid choice! Please try again.")
 
# if __name__ == "__main__":
#     main()
 
#using match-case
def main():
    ticketDAO = TicketDAO()
    ticketUI = TicketUI(ticketDAO)
   
    while True:
        ticketUI.displayMenu()
        choice = input("Enter your choice: ")
       
        match choice:
            case '1':
                ticketUI.addTicket()
            case '2':
                ticketUI.viewAllTickets()
            case '3':
                ticketUI.viewTicketById()
            case '4':
                print("Exiting...")
                return 0
                #sys.exit(0)
            case _:
                print("Invalid choice! Please try again.")
if __name__ == "__main__":
    main()