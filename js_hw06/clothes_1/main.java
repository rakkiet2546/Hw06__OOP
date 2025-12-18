
public class main {
    public static void main(String[] args) {
        
        Shirt myShirt = new Shirt(); 
        myShirt.Info();

        System.out.println();

        // ตัวอย่างการสร้าง Object แบบกำหนดค่า
        Shirt customShirt = new Shirt(Color.BLUE, Size.XL, 599.0);
        customShirt.Info();
    }
}
