'''
COLORS.PY: Color module

__author__  = "Namn Efternamn"
__version__ = "1.0.0"
__email__   = "namn.efternamn@elev.ga.dbgy.se"
'''

class bcolors:
    PURPLE = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def red(text):
    return bcolors.RED + text + bcolors.DEFAULT

def green(text):
    return bcolors.GREEN + text + bcolors.DEFAULT

def yellow(text):
    return bcolors.YELLOW + text + bcolors.DEFAULT

def blue(text):
    return bcolors.BLUE + text + bcolors.DEFAULT

def cyan(text):
    return bcolors.CYAN + text + bcolors.DEFAULT

def purple(text):
    return bcolors.PURPLE + text + bcolors.DEFAULT

def bold(text):
    return bcolors.BOLD + text + bcolors.DEFAULT
