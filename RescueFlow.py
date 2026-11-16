class Node:
    def __init__(self, patient_name, location, emergency_type, severity, ambulance=None):
        self.patient_name = patient_name
        self.location = location
        self.emergency_type = emergency_type
        self.severity = severity
        self.ambulance = ambulance
        self.next = None
class EmergencyLinkedList:
    def __init__(self):
        self.head = None

    def add_emergency(
        self,
        patient_name,
        location,
        emergency_type,
        severity,
        ambulance=None
    ):
        new_node = Node(
            patient_name,
            location,
            emergency_type,
            severity,
            ambulance
        )

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display_emergencies(self):
        if self.head is None:
            print("No emergency records found.")
            return

        current = self.head

        while current is not None:
            print("--------------------------------")
            print("Patient:", current.patient_name)
            print("Location:", current.location)
            print("Emergency:", current.emergency_type)
            print("Severity:", current.severity)

            if current.ambulance is not None:
                print("Ambulance:", current.ambulance)

            current = current.next

        print("--------------------------------")


class AmbulanceQueue:
    def __init__(self):
        self.ambulances = []

    def add_ambulance(self, ambulance):
        self.ambulances.append(ambulance)

    def dispatch_ambulance(self):
        if len(self.ambulances) == 0:
            print("No ambulance available.")
            return None

        return self.ambulances.pop(0)

    def display_ambulances(self):
        if len(self.ambulances) == 0:
            print("No ambulances available.")
            return

        print("\nAvailable Ambulances:")

        for ambulance in self.ambulances:
            print(ambulance)


class EmergencyPriorityQueue:
    def __init__(self):
        self.emergencies = []

    def add_emergency(
        self,
        patient_name,
        location,
        emergency_type,
        severity
    ):
        priority = {
            "Critical": 1,
            "High": 2,
            "Medium": 3,
            "Low": 4
        }

        emergency = {
            "patient_name": patient_name,
            "location": location,
            "emergency_type": emergency_type,
            "severity": severity,
            "priority": priority[severity]
        }

        self.emergencies.append(emergency)

        self.emergencies.sort(
            key=lambda x: x["priority"]
        )

    def dispatch_emergency(self):
        if len(self.emergencies) == 0:
            print("No emergency requests.")
            return None

        return self.emergencies.pop(0)

    def display_emergencies(self):
        if len(self.emergencies) == 0:
            print("No emergency requests.")
            return

        print("\nEmergency Priority Queue:")

        for emergency in self.emergencies:
            print(
                emergency["patient_name"],
                "-",
                emergency["severity"],
                "-",
                emergency["location"]
            )


class DispatchStack:
    def __init__(self):
        self.history = []

    def add_dispatch(
        self,
        patient_name,
        severity,
        ambulance
    ):
        record = {
            "patient_name": patient_name,
            "severity": severity,
            "ambulance": ambulance
        }

        self.history.append(record)

    def display_history(self):
        if len(self.history) == 0:
            print("No dispatch history found.")
            return

        print("\n========== DISPATCH HISTORY ==========")

        for record in reversed(self.history):
            print("--------------------------------")
            print("Patient:", record["patient_name"])
            print("Severity:", record["severity"])
            print("Ambulance:", record["ambulance"])

        print("--------------------------------")


class RescueFlow:
    def __init__(self):
        self.emergency_queue = EmergencyPriorityQueue()
        self.ambulance_queue = AmbulanceQueue()
        self.records = EmergencyLinkedList()
        self.dispatch_history = DispatchStack()

    def register_emergency(
        self,
        patient_name,
        location,
        emergency_type,
        severity
    ):
        self.emergency_queue.add_emergency(
            patient_name,
            location,
            emergency_type,
            severity
        )

        print("Emergency registered successfully.")

    def dispatch(self):
        emergency = self.emergency_queue.dispatch_emergency()

        if emergency is None:
            return

        ambulance = self.ambulance_queue.dispatch_ambulance()

        if ambulance is None:
            return

        self.records.add_emergency(
            emergency["patient_name"],
            emergency["location"],
            emergency["emergency_type"],
            emergency["severity"],
            ambulance
        )

        self.dispatch_history.add_dispatch(
            emergency["patient_name"],
            emergency["severity"],
            ambulance
        )

        print("\nEmergency Dispatched Successfully!")
        print("Patient:", emergency["patient_name"])
        print("Severity:", emergency["severity"])
        print("Ambulance:", ambulance)

    def menu(self):
        while True:
            print("\n====================================")
            print("          RESCUEFLOW")
            print("    Emergency Dispatch System")
            print("====================================")
            print("1. Register Emergency")
            print("2. View Pending Emergencies")
            print("3. Dispatch Emergency")
            print("4. View Emergency Records")
            print("5. View Available Ambulances")
            print("6. View Dispatch History")
            print("7. Exit")
            print("====================================")

            choice = input("Enter your choice: ")

            if choice == "1":

                patient_name = input(
                    "Enter patient name: "
                )

                location = input(
                    "Enter location: "
                )

                print("\nSelect Emergency Type:")
                print("1. Road Accident")
                print("2. Medical Emergency")
                print("3. Fire Emergency")
                print("4. Other")

                emergency_choice = input(
                    "Enter emergency type: "
                )

                if emergency_choice == "1":
                    emergency_type = "Road Accident"

                elif emergency_choice == "2":
                    emergency_type = "Medical Emergency"

                elif emergency_choice == "3":
                    emergency_type = "Fire Emergency"

                elif emergency_choice == "4":
                    emergency_type = "Other"

                else:
                    print("Invalid emergency type.")
                    continue

                print("\nSelect Severity:")
                print("1. Critical")
                print("2. High")
                print("3. Medium")
                print("4. Low")

                severity_choice = input(
                    "Enter severity: "
                )

                if severity_choice == "1":
                    severity = "Critical"

                elif severity_choice == "2":
                    severity = "High"

                elif severity_choice == "3":
                    severity = "Medium"

                elif severity_choice == "4":
                    severity = "Low"

                else:
                    print("Invalid severity.")
                    continue

                self.register_emergency(
                    patient_name,
                    location,
                    emergency_type,
                    severity
                )

            elif choice == "2":

                self.emergency_queue.display_emergencies()

            elif choice == "3":

                self.dispatch()

            elif choice == "4":

                self.records.display_emergencies()

            elif choice == "5":

                self.ambulance_queue.display_ambulances()

            elif choice == "6":

                self.dispatch_history.display_history()

            elif choice == "7":

                print("Thank you for using RescueFlow.")
                break

            else:

                print("Invalid choice. Please try again.")


# Create RescueFlow application

rescue = RescueFlow()


# Add available ambulances

rescue.ambulance_queue.add_ambulance(
    "Ambulance 101"
)

rescue.ambulance_queue.add_ambulance(
    "Ambulance 102"
)

rescue.ambulance_queue.add_ambulance(
    "Ambulance 103"
)


# Start application

rescue.menu()
