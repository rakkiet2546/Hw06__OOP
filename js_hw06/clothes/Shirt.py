from enum import Enum 

class Color (Enum):
    RED =  "Red"
    GREEN = "Green"
    BLACK = "Black"
    BLUE  = "Blue"
    YELLOW = "Yellow"     

class Size (Enum):
    S = "S"
    M = "M"
    L = "L"
    XL = "XL"
    XXL = "XXL"    

class Shirt : 
    def __init__(self , color = Color.RED  , size = Size.M , price  = 0.0):
        self.__color = color
        self.__size  = size    
        self.__price  = price

    def get_color(self):
        return self.__color
    
    def get_size(self):
        return self.__size
    
    def get_price(self):
        return self.__price
    
    ###SET####
    
    def set_color(self , color):
        self.__color = color
        
    def set_size(self , size):
        self.__size = size
    
    def set_price(self , price):
        self.__price = price
        
    def Info(self):
        print("--- shirt --")   
        print(f"Color : {self.__color.name}")
        print(f"Size  :{self.__size.name}")
        print(f"Price :{self.__price}")

    
        
        