class invalidticketerror(Exception):
    def __init__(self,message):
        self.message=message
        super().__init__(self.message)
        
class ticket:
    def __init__(self,id,issue):
        self.id=id
        self.issue=issue
        
def create_ticket(id,issue):
    if not id or not issue:
        raise invalidticketerror("ticket id and issue cannot be empty")
    return ticket(id,issue)

def main():
    try:
        ticket=create_ticket("123","")
        #ticket=create_ticket("12345","labs not working")
    except invalidticketerror as e:
        print(f"error in creating:{e.message}")
    finally:
        print("ticket process completed")
        
if __name__=="__main__":
    main()
    
        