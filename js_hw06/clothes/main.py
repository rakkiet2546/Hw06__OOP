from Shirt import Color, Shirt, Size

print(">>> Test 1 : Custom Shirt <<<")  
h1  = Shirt(Color.BLACK , Size.XL , 450.0 )
h1.Info()     

print(">>> Test 2 : Default Shirt <<<")
h2 = Shirt() 
h2.set_price(250.0)     
h2.Info()
    