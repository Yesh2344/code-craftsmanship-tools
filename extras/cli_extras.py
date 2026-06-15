import argparse

def main:
 parser = argparse.ArgumentParser(description='Code Craftsmanship Tools')
 parser.add_argument('--version', action='version', version='%(prog)s 1.0')
 args = parser.parse_args

if __name__ == '__main__':
 main