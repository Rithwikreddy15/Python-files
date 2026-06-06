class invalidcredentials(Exception):
    def __init__(self,message="incorrect login"):
        
        self.message=message
        super().__init__(self.message)
        
def login(user,password):
    correct_user="wipro"
    correct_pass="Wipro123"
    
    if user != correct_user or password != correct_pass:
        raise invalidcredentials()
    
    print("login done")
    
def main():
    try:
        user="sunny"
        password="Wipro@123"
        login(user,password)
    except invalidcredentials as e:
        print(f"login failed:{e.message}")
              
    finally:
    
        print("finally bloack")
        
if __name__=="__main__":
    main()

    
              