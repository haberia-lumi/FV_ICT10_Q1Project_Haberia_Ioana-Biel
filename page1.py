from pyscript import display, document

def order_summary(e):
    # Getting inputted order and checking if checked
    cookie = int(document.getElementById("cookie").value) if document.getElementById("cookie").checked else 0 # converting value to integer and checking whether it was clicked or not
    cheesecake = int(document.getElementById("cheesecake").value) if document.getElementById("cheesecake").checked else 0
    ensaymada = int(document.getElementById("ensaymada").value) if document.getElementById("ensaymada").checked else 0
    lecheflan = int(document.getElementById("lecheflan").value) if document.getElementById("lecheflan").checked else 0
    cupcake = int(document.getElementById("cupcake").value) if document.getElementById("cupcake").checked else 0

    # Computing total order price
    total = cookie + cheesecake + ensaymada + lecheflan + cupcake

    # Getting inputted customer information
    person = document.getElementById("name").value
    delivery = document.getElementById("place").value
    number = document.getElementById("contact").value

    #multiline string on the order of the person
    order = f'''Order Summary
    Name: {person}
    Delivery Address: {delivery}
    Contact Details: {number}
    Total: ₱{total}'''

    # Displaying multiline string
    document.getElementById("food").innerText = order
