
using System;

namespace Geometry
{
    public class Circle
    {
        protected double radius;
        
        public Circle(double radius)
        {
            this.radius = radius ;
        }
        public Circle() : this(1.0){}
        
        public double getRadius()
        {
            return radius ;
        }
        public void setRadius(double radius)
        {
            this.radius = radius ;
        }

        public double getArea()
        {
            return Math.PI * Math.Pow(radius , 2);
        }
        public double getCircumference()
        {
            return 2 * Math.PI * radius ;
        }

        public double getDiameter()
        {
            return 2 * radius ;
        }
        public void InfoCircle()
        {
            Console.WriteLine($"Circle: Radius = {radius:N2}, Area = {getArea():N2}, Diameter = {getDiameter():N2}, Circumference = {getCircumference():N2}");
        }
    }
}