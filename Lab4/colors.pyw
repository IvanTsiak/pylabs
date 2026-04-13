#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from tkinter import *
from tkinter.messagebox import showerror, showinfo
from tkinter.colorchooser import askcolor


def _noexist():
    showerror('Not implemented', 'Not yet available')


class GUIsample:
    def __init__(self, root):
        self._triple = (0.0, 0.0, 0.0)
        self._hexstr = '#ffffff'
        self._root = root
        self._config_root()
        self._create_menu()
        self._create_widgets()

    def _config_root(self):
        self._root.title('This is our main window!')
        self._root.geometry('350x200+250+150')

    def _create_menu(self):
        self._menu = Menu(self._root)
        self._root.config(menu=self._menu)
        self._create_file_menu()
        self._create_help_menu()

    def _create_file_menu(self):
        file = Menu(self._menu, tearoff=0)
        file.add_command(label='Close', command=self._root.destroy)
        self._menu.add_cascade(label='File', menu=file)

    def _create_help_menu(self):
        help = Menu(self._menu, tearoff=0)
        help.add_command(label='Help', command=_noexist)
        help.add_command(label='About', command=_noexist)
        self._menu.add_cascade(label='Help', menu=help)

    def _create_widgets(self):
        self._button1 = Button(self._root, text='Choose a color', relief=RAISED)
        self._button1.configure(command=self._button1_action)
        self._color_txt = Label(root, text='           ', bg=self._hexstr)
        self._rgb_txt = Label(root, text=self._hexstr, font=('TkTextFont', 24))

        self._button1.pack(expand=YES, fill=BOTH)
        self._color_txt.pack(expand=YES, fill=BOTH)
        self._rgb_txt.pack(expand=YES, fill=BOTH)

    def _button1_action(self):
        (self._color, self._hexstr) = askcolor()
        self._color_txt.configure(bg=self._hexstr)
        self._rgb_txt.config(text=self._hexstr)


root = Tk()

obj = GUIsample(root)

#print(triple, hexstr)
root.mainloop()

