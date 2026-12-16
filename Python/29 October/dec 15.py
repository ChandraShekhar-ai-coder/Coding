def endless():
    print("Still running...")
     # Calls itself BEFORE finishing the current frame!
    return True
    endless() 
endless()
