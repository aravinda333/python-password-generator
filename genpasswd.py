# Python code to generate passwords based on requirements.
#
# LICENSE                :     Apache 2.0 
# (C) Copyright 2026 - Aravind A (S/O Sindhu) - All Rights Reserved.          

import sys
import secrets
import string

def get_int_from_user(question: str):
     """
     Function to get an integer from the user. 

     NOTE: Terminates the program if there is an error while reading input. 
     """
     while True:
          # The user input.
          try:
           resp = input(question).strip()
          except Exception as e:
               print(f"\n[!] Cannot read response due to: {str(e)}.")
               print("    Exiting without generating password...\n")
               sys.exit(1)

          # If empty try again. 
          if len(resp) == 0:
               continue

          try:
               return int(resp)
          except:
               print("[!] Cannot parse your input as an integer. Please try again!\n")

def ask_yes_no_question(question: str):
     """
     Function to ask a yes/no question to user. 
     Returns ```True``` for a "Yes" and ```False```,
     for any other response.

     NOTE: Terminates the program if there is an error while reading input. 
     """
     while True:
          try:
               response = input(question).strip()
          except Exception as e:
               print(f"\n[!] Cannot read response due to: {str(e)}.")
               print("    Exiting without generating password...\n")
               sys.exit(1)

          if len(response) != 0:
               if response.lower() == "yes" or response.lower() == "y":
                    return True
               else:
                    break
     
     # Could not get a valid response / user provided "No" or 'N'/'n', etc. 
     return False

def main():
     print("[*] Welcome to secure password generator!\n")
     print("[?] Please answer the following questions... \n")

     # Asking the minimum length of the password required...
     length = get_int_from_user("[?] Please provide minimum length of the password: ")

     if length <= 0:
          print(f"\n[!] Length should be positive!")
          print("    Exiting without generating password...\n")
          sys.exit(1)

     # Asking the requirements the password should have. 
     print("")
     need_lower_case = ask_yes_no_question("[?] Do you need lower case characters (yes/no): ")
     need_upper_case = ask_yes_no_question("[?] Do you need upper case characters (yes/no): ")
     need_digits = ask_yes_no_question("[?] Do you need digits (yes/no): ")
     need_special_chars = ask_yes_no_question("[?] Do you need special characters (yes/no): ")

     # The "pool" of characters. 
     character_pool = []

     # The generated password will be stored here.
     generated_passwd = []

     # Grabbing one of each required characters based on specifications and,
     # also updating the pool of characters. 
     if need_lower_case:
          character_pool += string.ascii_lowercase
          generated_passwd += [secrets.choice(string.ascii_lowercase)] # We need atleast one lower case char.

     if need_upper_case:
          character_pool += string.ascii_uppercase
          generated_passwd += [secrets.choice(string.ascii_uppercase)] # We need atleast one upper case char.

     if need_special_chars:
          character_pool += string.punctuation
          generated_passwd += [secrets.choice(string.punctuation)] # <- We need atleast one special character.

     if need_digits:
          character_pool += string.digits
          generated_passwd += [secrets.choice(string.digits)] # <- We need atleast one digit. 

     print("")

     # If character pool is empty then we cannot do anything!
     if len(character_pool) == 0:
          print("[!] Cannot generate password as character pool is empty!")
          print("    Exiting without generating password...\n")
          sys.exit(1)

     # Now we check for a logic error. 
     if length < len(generated_passwd):
          print(f"[!] It's impossible to generate the password of required length: {length} "
                "with the character requirements provided!")
          print("    Exiting without generating password...\n")
          sys.exit(1)


     # Till the remaining length is achieved, append random characters from the pool. 
     while len(generated_passwd) < length:
          generated_passwd += [secrets.choice(character_pool)]

     # Finally we give one shuffle for the permutation (diffusion) of chars... 
     # This is an in-place operation. 
     secrets.SystemRandom().shuffle(generated_passwd)

     # Printing the password out...
     print(f"[*] Successfully generated password with requirements: {''.join(generated_passwd)} \n")

     # Success!
     sys.exit(0) 


if __name__ == "__main__":
     main()