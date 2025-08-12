class PrettyPrint:
  '''A class for pretty printing text in the terminal.'''
  def __init__(self):
    self.prefix = '    '

  def header(self, text: str) -> str:
    '''Print the text formatted as a header.'''
    print(f'{self.prefix}\033[1m{text}\033[0m\n')
  
  def content(self, text: str) -> str:
    '''Print the text formatted as normal text.'''
    print(f'{self.prefix}{text}')
  
  def list_item(self, text: str) -> str:
    '''Print the text formatted as a list item.'''
    print(f'{self.prefix}- {text}')
  
  def ask_input(self, text: str) -> str:
    '''Print input text and return input value.'''
    input_value = input(f'{self.prefix}\033[94m{text}\033[0m ')
    return input_value
  
  def success(self, text: str) -> str:
    '''Print the text formatted in green.'''
    print(f'{self.prefix}\033[92m{text}\033[0m\n')
  
  def warning(self, text: str) -> str:
    '''Print the text formatted in yellow.'''
    print(f'{self.prefix}\033[93m\u26A0  {text} \u26A0\033[0m\n')
  
  def error(self, text: str) -> str:
    '''Print the text formatted in red.'''
    print(f'{self.prefix}\033[91m\u274C {text} \u274C\033[0m\n')