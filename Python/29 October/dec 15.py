def endless():
    print("Still running...")
    endless()  # Calls itself BEFORE finishing the current frame!
    return True
endless()
