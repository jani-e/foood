#temporary
class Database:
  def __init__(self):
    self.data = {}
    self.data['Pie'] = ['apple', 'flour', 'sugar', 'butter']
    self.data['Cake'] = ['flour', 'sugar', 'eggs', 'butter']

  def show_all_dishes(self):
    return list(self.data.keys())

  def get_ingredients(self, dish):
    if dish not in self.data:
      return None
    return self.data.get(dish, [])