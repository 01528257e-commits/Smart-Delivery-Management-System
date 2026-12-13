# ==========================================================
# Smart Delivery Management System - Assignment 02
# ==========================================================

# ---------- 1) DeliveryAddress ----------
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        if city is None or city.strip() == "":
            raise ValueError("City cannot be empty or whitespace.")
        if street is None or street.strip() == "":
            raise ValueError("Street cannot be empty or whitespace.")
        if building_number <= 0:
            raise ValueError("Building number must be greater than 0.")

        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


# ---------- 2) Shipment ----------
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address):
        if tracking_code is None or tracking_code.strip() == "":
            raise ValueError("Tracking code cannot be empty or whitespace.")

        self._tracking_code = tracking_code
        self.Description = description
        self.Weight = weight
        self.UpdateDeliveryFee(delivery_fee)
        self.Destination = destination
        self.DeliveryAddress = delivery_address

    @property
    def TrackingCode(self):
        return self._tracking_code

    @property
    def Description(self):
        return self._description

    @Description.setter
    def Description(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Description cannot be empty or whitespace.")
        self._description = value

    @property
    def Weight(self):
        return self._weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = value

    @property
    def DeliveryFee(self):
        return self._delivery_fee

    @property
    def Destination(self):
        return self._destination

    @Destination.setter
    def Destination(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Destination cannot be empty or whitespace.")
        self._destination = value

    @property
    def DeliveryAddress(self):
        return self._delivery_address

    @DeliveryAddress.setter
    def DeliveryAddress(self, value):
        if value is None or not isinstance(value, DeliveryAddress):
            raise ValueError("A valid DeliveryAddress is required.")
        self._delivery_address = value

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self._delivery_fee = new_fee

    def _PrintCommonDetails(self):
        print(f"Tracking Code   : {self.TrackingCode}")
        print(f"Description     : {self.Description}")
        print(f"Weight          : {self.Weight:g} KG")
        print(f"Delivery Fee    : {self.DeliveryFee:g} EGP")

    def PrintShipment(self):
        print("Shipment")
        self._PrintCommonDetails()
        print(f"Estimated Cost  : {self.EstimatedCost:g} EGP")


# ---------- 3) StandardShipment ----------
class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)

    def PrintShipment(self):
        print("Standard Shipment")
        self._PrintCommonDetails()
        print(f"Estimated Cost  : {self.EstimatedCost:g} EGP")


# ---------- 4) ExpressShipment ----------
class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.ExtraFee = extra_fee

    @property
    def ExtraFee(self):
        return self._extra_fee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if value < 0:
            raise ValueError("Extra fee must be greater than or equal to 0.")
        self._extra_fee = value

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.ExtraFee

    def PrintShipment(self):
        print("Express Shipment")
        self._PrintCommonDetails()
        print(f"Extra Fee       : {self.ExtraFee:g} EGP")
        print(f"Estimated Cost  : {self.EstimatedCost:g} EGP")


# ---------- 5) InternationalShipment ----------
class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.DestinationCountry = destination_country
        self.CustomsFee = customs_fee

    @property
    def DestinationCountry(self):
        return self._destination_country

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Destination country cannot be empty or whitespace.")
        self._destination_country = value

    @property
    def CustomsFee(self):
        return self._customs_fee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if value < 0:
            raise ValueError("Customs fee must be greater than or equal to 0.")
        self._customs_fee = value

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.CustomsFee

    def PrintShipment(self):
        print("International Shipment")
        self._PrintCommonDetails()
        print(f"Destination Country : {self.DestinationCountry}")
        print(f"Customs Fee         : {self.CustomsFee:g} EGP")
        print(f"Estimated Cost      : {self.EstimatedCost:g} EGP")


# ---------- 6) DeliveryCenter ----------
class DeliveryCenter:
    CAPACITY = 20

    def __init__(self, center_name):
        if center_name is None or center_name.strip() == "":
            raise ValueError("Center name cannot be empty or whitespace.")
        self.CenterName = center_name
        self.__shipments = [None] * DeliveryCenter.CAPACITY

    # Indexer: get a shipment by position
    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.CAPACITY:
            return self.__shipments[index]
        return None

    # Indexer: set a shipment at a position
    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.CAPACITY:
            if shipment is not None and not isinstance(shipment, Shipment):
                raise TypeError("Only Shipment objects can be stored.")
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        if not isinstance(shipment, Shipment):
            raise TypeError("Only Shipment objects can be added.")

        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, tracking_code):
        for i in range(DeliveryCenter.CAPACITY):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.TrackingCode == tracking_code:
                for j in range(i, DeliveryCenter.CAPACITY - 1):
                    self.__shipments[j] = self.__shipments[j + 1]
                self.__shipments[DeliveryCenter.CAPACITY - 1] = None
                return True
        return False

    def PrintAllShipments(self):
        print("\n========================================")
        print(f"Delivery Center : {self.CenterName}")
        print("========================================")
        found_any = False

        for shipment in self.__shipments:
            if shipment is not None:
                print()
                shipment.PrintShipment()
                print("----------------------------------------")
                found_any = True

        if not found_any:
            print("There are no shipments in this delivery center.")


# ---------- Input helper functions ----------
def read_float(message, minimum=None):
    while True:
        try:
            value = float(input(message))
            if minimum is not None and value < minimum:
                print(f"Please enter a value greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def read_positive_integer(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value
            print("Please enter an integer greater than 0.")
        except ValueError:
            print("Please enter a valid whole number.")


def read_non_empty(message):
    while True:
        value = input(message)
        if value.strip() != "":
            return value
        print("This field cannot be empty.")


def read_shipment_data(shipment_type):
    print(f"\nEnter {shipment_type.__name__} Data")

    tracking_code = read_non_empty("Tracking Code: ")
    description = read_non_empty("Description: ")
    weight = read_float("Weight (KG): ", 0.0000001)
    delivery_fee = read_float("Delivery Fee (EGP): ", 0.0000001)
    destination = read_non_empty("Destination: ")

    city = read_non_empty("Delivery Address - City: ")
    street = read_non_empty("Delivery Address - Street: ")
    building_number = read_positive_integer("Delivery Address - Building Number: ")
    delivery_address = DeliveryAddress(city, street, building_number)

    if shipment_type is ExpressShipment:
        extra_fee = read_float("Extra Fee (EGP): ", 0)
        return ExpressShipment(tracking_code, description, weight, delivery_fee,
                               destination, delivery_address, extra_fee)

    if shipment_type is InternationalShipment:
        country = read_non_empty("Destination Country: ")
        customs_fee = read_float("Customs Fee (EGP): ", 0)
        return InternationalShipment(tracking_code, description, weight, delivery_fee,
                                     destination, delivery_address, country, customs_fee)

    return StandardShipment(tracking_code, description, weight, delivery_fee,
                            destination, delivery_address)


# ---------- main ----------
def main():
    print("===== Smart Delivery Management System =====")

    center_name = read_non_empty("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    shipment_types = [
        StandardShipment,
        ExpressShipment,
        InternationalShipment
    ]

    for shipment_type in shipment_types:
        while True:
            try:
                shipment = read_shipment_data(shipment_type)
                if center.AddShipment(shipment):
                    print("Shipment added successfully.")
                else:
                    print("Delivery center is full.")
                break
            except ValueError as error:
                print(f"Invalid data: {error}. Please enter this shipment again.\n")

    # 8. Print all shipments
    center.PrintAllShipments()

    # 9. Search for a shipment using its tracking code
    search_code = input("\nEnter a tracking code to search: ")
    found = None

    for i in range(DeliveryCenter.CAPACITY):
        shipment = center[i]
        if shipment is not None and shipment.TrackingCode == search_code:
            found = shipment
            break

    if found is not None:
        print("\nShipment found:")
        found.PrintShipment()
    else:
        print("Shipment not found.")

    # 10. Remove one shipment using its tracking code
    remove_code = input("\nEnter the tracking code of the shipment to remove: ")
    if center.RemoveShipment(remove_code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found. Nothing was removed.")

    # 11. Print the remaining shipments
    center.PrintAllShipments()


if __name__ == "__main__":
    main()
