class Access:
    def __init__(self, email: str, password: str):
        self.__email = email
        self.__password = password

    def get_password(self):
        return self.__password

    def recover_password(self):
        email = input("Confirm yout email to receive your password: ")
        if (email == self.__email):
            print(f"Your password is {self.__password}\n")
        else:
            print("There is no account registered with this email. "
                  "Try again later!\n")


if __name__ == "__main__":
    user = Access("cdanielf23@gmail.com", "123456")
    print(dir(user))
    user.recover_password()
