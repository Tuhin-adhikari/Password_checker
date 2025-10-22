from random import randint

def pass_check(password : str, length : int):
    letters = [str(i) for i in range(10)]
    passwords = set()
    
    while True:
        pas = ''.join(letters[randint(0, len(letters) - 1)] for _ in range(length))
        
        passwords.add(pas)
        
        print(f"The created password is {pas}")
            
        if pas == password:
            print(f"The correct password is {pas}. Found in {len(passwords)} number of tries.")
            break
        

if __name__ == "__main__":
    pass_check("1234", 4)