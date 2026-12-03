# ==========================================================
# Smart Delivery Management System
# ==========================================================
import copy


# ==========================================================
# Classes
# ==========================================================

# ---------- 1) DeliveryAddress ----------
class DeliveryAddress:
    # Constructor: initializes all fields
    def __init__(self, city, street, building_number):
        self.City = city                        # string
        self.Street = street                    # string
        self.BuildingNumber = building_number   # int

    # Returns the complete address as one string
    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


# ---------- 2) Shipment ----------
class Shipment:
    # Constructor: receives trackingCode, description, weight, deliveryFee, destination
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        # Private fields (underscore prefix)
        self._tracking_code = tracking_code
        self._delivery_fee = delivery_fee
        # Use the properties so validation runs from the start
        self.Description = description
        self.Weight = weight
        self.Destination = destination

    # TrackingCode: read-only (no setter)
    @property
    def TrackingCode(self):
        return self._tracking_code

    # Description: read/write with validation (must not be empty)
    @property
    def Description(self):
        return self._description

    @Description.setter
    def Description(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Description cannot be empty")
        self._description = value

    # Weight: read/write with validation (must be greater than 0)
    @property
    def Weight(self):
        return self._weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0")
        self._weight = value

    # DeliveryFee: public getter, no public setter
    # (it can only be changed through UpdateDeliveryFee)
    @property
    def DeliveryFee(self):
        return self._delivery_fee

    # EstimatedCost: calculated property = DeliveryFee + (Weight * 5)
    @property
    def EstimatedCost(self):
        return self._delivery_fee + (self._weight * 5)

    # Updates the fee only when the new fee is greater than 0
    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    # Prints all shipment information, including the estimated cost
    def PrintShipment(self):
        print(f"Tracking Code: {self.TrackingCode}")
        print(f"Description: {self.Description}")
        print(f"Weight: {self.Weight:g} KG")
        print(f"Delivery Fee: {self.DeliveryFee:g} EGP")
        print(f"Destination: {self.Destination.GetFullAddress()}")
        print(f"Estimated Cost: {self.EstimatedCost:g} EGP")


# ---------- 3) DeliveryCenter ----------
class DeliveryCenter:
    CAPACITY = 10

    def __init__(self):
        # Private list that stores up to 10 shipments (None = empty slot)
        self._shipments = [None] * DeliveryCenter.CAPACITY

    # Indexer (get): returns the shipment at the given position
    # Returns None if the index is invalid
    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.CAPACITY:
            return self._shipments[index]
        return None

    # Indexer (set): replaces the shipment at the given position
    # Does nothing if the index is invalid
    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.CAPACITY:
            self._shipments[index] = shipment

    # Adds the shipment to the first available position
    # Returns True if added, False if the delivery center is full
    def AddShipment(self, shipment):
        for i in range(DeliveryCenter.CAPACITY):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False


# ==========================================================
# main
# ==========================================================

# Helper: read a whole number, ask again if the input is invalid
def read_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a whole number.")


# Helper: read a number, ask again if the input is invalid
def read_float(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a number.")


# Reads the data of one shipment and returns a Shipment object
def read_shipment(number):
    print(f"Enter Shipment {number} Data")

    # Repeat until the data passes validation
    while True:
        code = input("Tracking Code: ")
        description = input("Description: ")
        weight = read_float("Weight: ")
        fee = read_float("Delivery Fee: ")
        city = input("City: ")
        street = input("Street: ")
        building = read_int("Building Number: ")

        address = DeliveryAddress(city, street, building)
        try:
            return Shipment(code, description, weight, fee, address)
        except ValueError as error:
            print(f"Invalid data: {error}. Please enter the data again.\n")


def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read three shipments and add each one to the center
    for i in range(1, 4):
        shipment = read_shipment(i)
        if center.AddShipment(shipment):
            print("\nShipment added successfully.\n")
        else:
            print("\nDelivery center is full.\n")

    # d. Print the three shipments using the indexer
    print("--- All Shipments ---")
    for i in range(3):
        center[i].PrintShipment()
        print()

    # e. Ask the user to enter a tracking code
    code = input("Enter a tracking code to search: ")

    # f. Print the shipment if found, otherwise print "Shipment not found"
    found = None
    for i in range(DeliveryCenter.CAPACITY):
        item = center[i]
        if item is not None and item.TrackingCode == code:
            found = item
            break

    if found is not None:
        print(f"Shipment found: {found.TrackingCode} - {found.Description}")
    else:
        print("Shipment not found")

    # g. Demonstrate the DeliveryAddress copy behavior
    print("\n--- DeliveryAddress Copy Demo ---")
    original = DeliveryAddress("Cairo", "Tahrir Street", 15)
    duplicate = copy.copy(original)       # independent copy
    duplicate.City = "Alexandria"         # modify the copy only
    duplicate.Street = "Corniche Street"
    duplicate.BuildingNumber = 20
    print("Original:", original.GetFullAddress())
    print("Copy:", duplicate.GetFullAddress())


if __name__ == "__main__":
    main()
