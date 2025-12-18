from clothers.Color import Color 
from clothers.Size  import Size

# Represents a Shirt with color, size, and price attributes.
class Shirt :
    def __init__(self, color: Color = Color.BLACK, size: Size = Size.XL, price: float = 500.0):
        self.__color = color
        self.__size  =  size
        self.__price = price
    #GET
    def get_color(self):
        return self.__color
    
    def get_size(self): 
        return self.__size
    
    def get_price(self):
        return self.__price
    
    #SET
    
    def set_color(self , color):
        self.__color = color 
    
    def set_size(self , size): 
        self.__size = size
    
    def set_price(self , price):
        self.__price = price  
    
    def Info(self):
        print("---Shrit---")      
        print(f"Color : {self.__color}")
        print(f"Size  : {self.__size}")
        print(f"Price : {self.__price:.2f}")