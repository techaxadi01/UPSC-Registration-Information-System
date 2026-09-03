import os
from time import sleep as S
import db_connection as DB_C
import Login as L
import Admin as A
import User as U
import Log_Creator as L_C

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == "__main__":
    DB_C.CONNECT()
    clear_screen()

    while True:
        try:
            print("Select an Option :\n\t 1. Admin Login\n\t 2. User Login\n\t 3. Exit")
            ch_log = input("Enter your Choice : ").strip()
            clear_screen()

            if ch_log == '1':
                while True:
                    al = L.ADMIN_LOGIN()
                    S(1)
                    if al == 'TRUE':
                        while True:
                            input("\n Press Enter to Continue")
                            clear_screen()
                            print("Select an Option :"
                                  "\n\t 1. View User Details"
                                  "\n\t 2. Change Password of a User"
                                  "\n\t 3. Add User"
                                  "\n\t 4. Remove User"
                                  "\n\t 5. Check Log"
                                  "\n\t 6. Log Out")
                            ch_a = input("Enter your Choice : ").strip()
                            clear_screen()

                            if ch_a == '1':
                                A.PRINT_ID()
                                A.VIEW_USER()
                            elif ch_a == '2':
                                A.PRINT_ID()
                                A.CHANGE_PW()
                            elif ch_a == '3':
                                A.ADD_USER()
                            elif ch_a == '4':
                                A.PRINT_ID()
                                A.REMOVE_USER()
                            elif ch_a == '5':
                                A.VIEW_LOG()
                            elif ch_a == '6':
                                print("Logging Out ...")
                                S(1)
                                clear_screen()
                                break
                            else:
                                print("Invalid Choice! Try Again ...")
                                S(1)
                        break
                    elif al == 'EXIT':
                        break

            elif ch_log == '2':
                while True:
                    L_C.START_FETCH()
                    ul = L.USER_LOGIN()
                    S(1)
                    if ul == 'TRUE':
                        while True:
                            input("\n Press Enter to Continue")
                            clear_screen()
                            print("Select an Option :"
                                  "\n\t 1. View Details"
                                  "\n\t 2. Modify Details"
                                  "\n\t 3. Add Entry"
                                  "\n\t 4. Remove Entry"
                                  "\n\t 5. Log Out")
                            ch_u = input("Enter your Choice : ").strip()
                            clear_screen()

                            if ch_u == '1':
                                U.PRINT_ADM()
                                U.VIEW()
                            elif ch_u == '2':
                                U.PRINT_ADM()
                                U.MODIFY()
                            elif ch_u == '3':
                                U.ADD()
                            elif ch_u == '4':
                                U.PRINT_ADM()
                                U.REMOVE()
                            elif ch_u == '5':
                                print("Logging Out ...")
                                L_C.INSERT_LOG()
                                S(1)
                                clear_screen()
                                break
                            else:
                                print("Invalid Choice! Try Again ...")
                                S(1)
                        break
                    elif ul == 'EXIT':
                        break

            elif ch_log == '3':
                print("Thank You, Have a Great Day")
                S(1)
                break
            else:
                print("Invalid Choice! Try Again ...")
                S(1)

        except Exception as exc:
            print("An Error Occurred !!!\n Enter 'Show' to View Error\n Hit Enter to Continue")
            if input().strip().upper() == 'SHOW':
                print(exc)
            input("\n Hit Enter to Continue")

    DB_C.DISCONNECT()
