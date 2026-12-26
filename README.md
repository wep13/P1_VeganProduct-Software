> **Project of the Master in AI Development — Module “Python Programming”**<br>
> Student: Michele Assirelli

# BioMarket inventory management

A simple command-line program, written in Python, to manage the inventory and sales of BioMarket s.a.s.

## Features

- Add new products or increase the quantity of existing ones
- List the products in the inventory
- Register sales, checking the available quantity
- Show the total gross and net profit

## Requirements

Python 3. Only the standard library is used (`csv`, `os`), so there is nothing to install.

## How to run

From the project folder:

```
python project_main.py
```

## Commands

| Command | Description |
|---|---|
| `add` | Adds a product to the inventory |
| `inventory_list` | Shows all the products in the inventory |
| `sell` | Registers a sale (the stock is not updated) |
| `profit` | Shows the total gross and net profit |
| `help` | Shows all the available commands |
| `close` | Closes the program |

## Project structure

| File | Content |
|---|---|
| `project_main.py` | Main program: creates the data files and handles the commands |
| `project_functions.py` | Functions used by the commands |

## Data files

The program creates these files in the folder it is run from, if they do not exist:

| File | Columns |
|---|---|
| `inventory.csv` | Item, Quantity, Sell Price, Buy Price |
| `profits.csv` | Gross Profit, Net Profit |

Decimal numbers can be typed with either `.` or `,`.
