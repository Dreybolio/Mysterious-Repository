class RepoProtection():
    def __init__(self):
        self.bypassed_pass = False


    def main(self):
        if (not self.bypassed_pass):
            entered = input("Enter the Password: \n")
            if (entered == "4356822fd680ca6c826ee6619ab7371dc990f12e4ab6082b55dd1d6d841dcafb"):
                self.bypassed_pass = True
            else:
                print("Wrong!")
                exit()
        print("Good Job! You now have access to the super-well protected repository: https://github.com/Dreybolio/Mysterious-Repository")
        

    

if __name__ == "__main__":
    prog = RepoProtection()
    prog.main()