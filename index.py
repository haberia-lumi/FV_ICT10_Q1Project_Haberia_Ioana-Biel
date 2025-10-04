from pyscript import display, document

#String
restaurant_name = "Sweet Haven Bakery"
owner_name = "Owner: Ioana Haberia"
business_hours = "10:00 am - 6:00 pm"
popular_item_price = "₱75"
cheese_cake = "₱80"
leche_flan = "₱55"
ensay_mada = "₱85"
cup_cake = "₱60"

#Tuple
product_names = ['cookies', 'ensaymada', 'cakes']
common_allergens = ['gluten','milk','eggs']

#Integer
year_established = 2025

#Boolean
has_delivery = False

#Float
tax_rate = 0.08

#Dictionary
menu_prices = {'cookies':'₱75', 'cheesecake':'₱80', 'lecheflan':'₱55', 'ensaymada':'₱85', 'cupcake':'₱60'}

display(restaurant_name,target= "restaurantname")
display(owner_name,target= "ownerName")
display(year_established,target= "yearFounded")

display(popular_item_price,target= "cookies")
display(cheese_cake,target= "cheesecake")
display(leche_flan,target= "lecheflan")
display(ensay_mada,target= "ensaymada")
display(cup_cake,target= "cupcake")


display(business_hours,target= "hours")


