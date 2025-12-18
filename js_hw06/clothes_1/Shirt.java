

enum Color {
    RED,
    GREEN,
    BLACK,
    BLUE,
    YELLOW
}

enum Size {
    S,
    M,
    L,
    XL,
    XXL
}


public class Shirt {
 
    private Color color;
    private Size size;
    private double price;


    public Shirt() {
        this.color = Color.RED;
        this.size = Size.M;
        this.price = 0.0;
    }


    public Shirt(Color color, Size size, double price) {
        this.color = color;
        this.size = size;
        this.price = price;
    }

    // --- Getters ---
    public Color getColor() {
        return color;
    }

    public Size getSize() {
        return size;
    }

    public double getPrice() {
        return price;
    }

    // --- Setters ---
    public void setColor(Color color) {
        this.color = color;
    }

    public void setSize(Size size) {
        this.size = size;
    }

    public void setPrice(double price) {
        this.price = price;
    }

    // --- Info ---
    public void Info() {
        System.out.println("--- shirt --");
        System.out.println("Color : " + color);
        System.out.println("Size  : " + size);
        System.out.println("Price : " + price);
    }
}
