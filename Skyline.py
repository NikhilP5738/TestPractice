TICKET_PRICES = {
    "vancouver" : {"economy" : 350, "business": 650, "first class": 950 },
    "jamaica": {"economy": 550, "business": 950, "first class": 1450 },
    "london" : {"economy": 750, "business": 2350, "first class": 2000 },
    "dubai": {"economy": 1100, "business": 1800 , "first class": 1950 },

}
def my_information(name, age, destination, travelclass, loyalty, checkedbags, insurance):
    if destination == "vancouver":
        if travelclass == "economy":
            OGprice = 350
        if travelclass == "business":
            OGprice = 650
        if travelclass == "first class":
            OGprice = 950
    if destination == "jamaica":
        if travelclass == "economy":
            OGprice = 550
        if travelclass == "business":
            OGprice = 950
        if travelclass == "first class":
            OGprice = 1450
    if destination == "london":
        if travelclass == "economy":
            OGprice = 750
        if travelclass == "business":
            OGprice = 1250
        if travelclass == "first class":
            OGprice = 2000
    if destination == "dubai":
        if travelclass == "economy":
            OGprice = 1100
        if travelclass == "business":
            OGprice = 1800
        if travelclass == "first class":
            OGprice = 2750



    if age < 12:
        age_discount = OGprice * 0.25
    elif age >= 65:
        age_discount = OGprice * 0.15
    else:
        age_discount = 0
    price = OGprice- age_discount


    if loyalty == "yes":
        loyalty_discount = price * 0.10
    else:
        loyalty_discount = 0
    total_discounts = age_discount + loyalty_discount
    updatedticketprice = OGprice - total_discounts

    if checkedbags > 1:
        baggage_charges = (checkedbags - 1) * 45
    else:
        baggage_charges = 0

    if insurance == "yes":
        insurance_charge = 75
    else:
        insurance_charge = 0

    servicefee = updatedticketprice * 0.05
    final_amount = updatedticketprice + baggage_charges + insurance_charge + servicefee

    print("Welcome to SkyLink Airlines")
    print("Name: " + name)
    print("Age: " + str(age))
    print("Destination: " + destination)
    print("Travel Class: " + travelclass)
    print("Loyalty:" + loyalty)
    print("Checkedbags: " + str(checkedbags))
    print("Insurance: " + str(insurance))
    print("Original price" + str(OGprice))
    print("Discounts: " + str(total_discounts))
    print("Baggage charges: " + str(baggage_charges))
    print("Insurance charges: " + str(insurance_charge))
    print("Service fee: " + str(servicefee))
    print("Final Amount: " + str(final_amount))
    print(f"Name: {name}, Age: {age}, Destination: {destination}, TravelClass: {travelclass}, Loyalty Status: {loyalty}, Amount of Checked Bags: {checkedbags}, Insurance: {insurance}")
my_information("Nikhil", 17,  "vancouver", "first class", "none", 4, "none")

