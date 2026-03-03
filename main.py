from tkinter import *
from tkinter import filedialog
from tkinter import ttk
import csv
import organPrices as prices

root = Tk()

def refresh(window = root):
    window.update()
    window.update_idletasks()

def sellOrgans(organ = "heart", count = 1):
    newMoney = prices.organPrices[organ] * count + moneyXD.get()
    moneyXD.set(newMoney)

    print(f"You monster. You have ${moneyXD.get()}!")

root.title("Animal Organ Harvesting")
root.minsize(384, 256)
root.maxsize(1920, 1080)
screen_width = root.winfo_width()
screen_height = root.winfo_height()

frame = ttk.Frame(root, padding=(8,8,8,8))
frame.grid(column=0, row=0, sticky=(N, W, E, S))

organToHarvest = StringVar()
widget = ttk.Entry(frame, textvariable=organToHarvest).grid(column=0,row=0)

moneyXD = IntVar()
moneyWidget = ttk.Label(frame, text=f"${moneyXD.get()}").grid(column=2, row=0, sticky=E)

organsHarvested = "Sell 4 hearts"
widget2 = ttk.Button(frame, text=organsHarvested, command=sellOrgans).grid(column=0,row=1)

root.mainloop()