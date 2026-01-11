import random
from pyfiglet import Figlet
from termcolor import colored
fonts = ['slant','banner3-D','big','block',
         'bubble','digital','doom','isometrical',
         'mini','small','starwars']

colors = ['red','green','yellow','blue',
          'magenta','cyan']

F = Figlet(font=random.choice(fonts))

print(colored(F.renderText("I Love You Nupur"),
              random.choice(colors)))
