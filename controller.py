class Controller:
  def __init__(self, database, pretty_print):
    self.database = database
    self.PP = pretty_print

  def start(self):
    print('')
    self.show_options()
    while True:
      option = self.PP.ask_input('Choose an option: ')
      print('')
      match option:
        case '1':
          self.show_all_dishes()
        case '2':
          self.show_dish_data()
        case '3':
          self.add_dish()
        case '4':
          self.modify_dish()
        case '5':
          self.delete_dish()
        case '0':
          self.PP.success('Exiting...')
          break
        case 'H' | 'h':
          self.show_options()
        case _:
          self.PP.warning('Invalid option, please try again. Select H for help.')

  def show_not_implemented_error(self, function_name: str):
    self.PP.error(f'Function [{function_name}] is not implemented yet.')

  def show_all_dishes(self):
    dishes = self.database.show_all_dishes()
    if not dishes:
      self.PP.error('No dishes available.')
      return
    self.PP.content('Found dishes:')
    for dish in dishes:
      self.PP.list_item(dish)
    print('')

  def show_dish_data(self):
    dishes = self.database.show_all_dishes()
    if not dishes:
      self.PP.error('No dishes available.')
      return
    dish_name = self.PP.ask_input('Enter the dish name: ')
    print('')
    ingredients = self.database.get_ingredients(dish_name)
    if ingredients is None:
      self.PP.error(f'Dish "{dish_name}" not found.')
      return
    self.PP.content(f'Ingredients for {dish_name}:')
    for ingredient in ingredients:
      self.PP.list_item(ingredient)
    print('')

  def add_dish(self):
    self.show_not_implemented_error('add_dish')

  def modify_dish(self):
    self.show_not_implemented_error('modify_dish')

  def delete_dish(self):
    self.show_not_implemented_error('delete_dish')

  def show_options(self):
    self.PP.content('Available options:')
    self.PP.content('1) Show all dish names')
    self.PP.content('2) Show dish information')
    self.PP.content('3) Add a new dish')
    self.PP.content('4) Modify an existing dish')
    self.PP.content('5) Delete a dish')
    self.PP.content('0) Exit')
    self.PP.content('H) Show this help again')
    print('')