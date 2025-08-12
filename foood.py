from controller import Controller
from database import Database
from pretty_print import PrettyPrint
import os
import sys

if __name__ == '__main__':
  os.system('cls' if os.name == 'nt' else 'clear')
  PP = PrettyPrint()
  db = Database()

  PP.success(f'Arguments: {sys.argv[1:]}')
  PP.header('Welcome to the Foood App!')
  PP.content('This is a simple application to manage your favorite dishes.')
  
  controller = Controller(db, PP)
  controller.start()