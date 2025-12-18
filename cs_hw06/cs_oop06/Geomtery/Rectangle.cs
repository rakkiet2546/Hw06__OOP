using System;

namespace Geometry
{
    public class Rectangle
    {
        private double width;
        private double height;

        public Rectangle(double width, double height)
        {
            this.width = width;
            this.height = height;
        }

        public Rectangle() : this(1.0, 1.0) { }

        public double getWidth()
        {
            return width;
        }

        public void setWidth(double width)
        {
            this.width = width;
        }

        public double getHeight()
        {
            return height;
        }

        public void setHeight(double height)
        {
            this.height = height;
        }

        public double getArea()
        {
            return width * height;
        }

        public double getPerimeter()
        {
            return 2 * (width + height);
        }

        public void InfoRectangle()
        {
            Console.WriteLine($"Rectangle: Width = {width:N2}, Height = {height:N2}, Area = {getArea():N2}, Perimeter = {getPerimeter():N2}");
        }
    }
}
