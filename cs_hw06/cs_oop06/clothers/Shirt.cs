
namespace Shirt
{
    public class Shirt
    {
        private Color color ;
        private  Size size ;
        private double price ;
        
        public Shirt(Color color , Size size , double price)
        {
            this.color = color ;
            this.size = size ;
            this.price = price ;
        
        }
        public Shirt() : this(Color.Blue , Size.Medium , 500.0){}
        
        public Color getColor()
        {
            return color ;
        }
        public Size getSize()
        {
            return size ;
        }
        public double getPrice()
        {
            return price ;
        }
        
        public void setColor(Color color)
        {
            this.color = color ;
        }
        public void setSize(Size size)
        {
            this.size = size ;
        }
        public void setPrice(double price)
        {
            this.price = price ;
        }
        
        public void InfoShirt()
        {
            System.Console.WriteLine($"Color : " + this.color);
            System.Console.WriteLine($"Size : " + this.size);
            System.Console.WriteLine($"Price : " + this.price.ToString("F2"));
        }
    }
}