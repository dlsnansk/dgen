#!/usr/bin/env python3
# dgen.py
#
# Description-Generator - CLI tool that helps YOU write [FILE_DESCRIPTION] in [VAL_FORMAT] for [YOUR_PROGS].
#
# Version:    1.0v
# Author:     dlsnansk
# License:    SL-00


import sys, os


# [VAR_VAULT_STR]
na_smb=('"', "'", '`', '~', '!', '?', '@', '#', '№', '$', '%', '^', '&', '*', '(', ')', '[', ']', '{', '}', '=', '+', '|', ';', ':', ',', '.', '<', '>')    # not_allowed_symbols

pp=''     # prog_path
pi=''     # prog_interpreter

pns=''    # prog_name_short
pe=''     # prog_extension

pnl=''    # prog_name_long
pd=''     # prog_description

pv=''     # prog_version
pa=''     # prog_author
pl=''     # prog_license
# [VAR_VAULT_END]


def make_desc():
  val_desc=(f'''
#{pp} {pi}
# {pns}.{pe}
#
# {pnl} - {pd}
#
# Version:    {pv}
# Author:     {pa}
# License:    {pl}
''')
  return val_desc


def cl():
  os.system('cls'if os.name=='nt'else 'clear')


def main():
  global pp, pi, pns, pe, pnl, pd, pv, pa, pl

  while True:
    cl()
    while True:

      pp=input('Enter the [PROG_PATH]:              ').strip()
      pi=input('Enter the [PROG_INTERPRETOR]:       ').strip()
      print('')

      pns=input('Enter the [PROG_NAME_SHORT]:        ').strip()
      pe=input('Enter the [PROG_EXT_NO_DOT]:        ').strip()
      print('')


      pnl=input('Enter the [PROG_NAME_LONG]:         ').strip()
      pd=input('Enter the [PROG_DESCRIPTION]:       ').strip()
      print('')

      pv=input('Enter the [PROG_VERSION]:           ').strip()
      pa=input('Enter the [PROG_AUTHOR]:            ').strip()
      pl=input('Enter the [PROG_LICENSE]:           ').strip()

      print(f'\n')
      print(make_desc())
      print(f'\n')

      usr_cnt=input(f'[A]gain / [Q]uit ? ').strip().lower()
      if usr_cnt=='a':
        cl()
        break
      else:
        cl()
        sys.exit()

try:
  main()
except KeyboardInterrupt:
  print(f'\n[DGEN] has been stopped...\n')
except Exception as e:
  print(f'\n[ERROR] -> [{e}]\n')
