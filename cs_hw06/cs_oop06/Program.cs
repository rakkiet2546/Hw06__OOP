namespace Shirt;

using cs_oopwork06;
using Geometry;


public class Program
{
    public static void Main(string[] args)
    {
        
        Shirt myShirt = new Shirt();

        
        Console.WriteLine("--- Default Shirt ---");
        myShirt.InfoShirt();

        
        Shirt redShirt = new Shirt(Color.Red, Size.Large, 599);
        
        
        Console.WriteLine("\n--- Custom Shirt ---");
        redShirt.InfoShirt();

       
        myShirt.setColor(Color.Green);
        myShirt.setSize(Size.Small);
        myShirt.setPrice(499);

        // Print the updated information
        Console.WriteLine("\n--- Updated Default Shirt ---");
        myShirt.InfoShirt();

        Console.WriteLine("\n--- Circle ---");
        Circle c1 = new Circle(5);
        c1.InfoCircle();
        Console.WriteLine("\n--- Circle Set---");
        Circle c2 = new Circle();
        c1.setRadius(10);
        c2.InfoCircle();

        Console.WriteLine("\n--- Rectangle ---");
        Rectangle r1 = new Rectangle(10, 20);
        r1.InfoRectangle();
        Console.WriteLine("\n--- Rectangle Set---");
        Rectangle r2 = new Rectangle();
        r2.setWidth(15);
        r2.setHeight(25);
        r2.InfoRectangle();


        Console.WriteLine("\n--- Cylinder ---");
        Cylinder cy1 = new Cylinder(5, 10);
        cy1.CyInfo();
    }
}
