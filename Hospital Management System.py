class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def show_info(self):
        print(f"Name : {self.name}, Age : {self.age}, Gender : {self.gender}")
    

class Doctor(Person):
    def __init__(self, name, age, gender, specialization):
        super().__init__(name, age, gender)
        self.specialization = specialization

    def show_info(self):
        super().show_info()
        print(f"Specialzation : {self.specialization}")


class Patient(Person):
    def __init__(self, name, age, gender, disease):
        super().__init__(name, age, gender)
        self.__disease = disease
        self.assigned_doctor = None

    def get_disease(self):
        return self.__disease
    
    def set_disease(self, new_disease):
        self.__disease = new_disease

    def show_info(self):
        super().show_info()
        print(f"Disease : {self.__disease}")
        if self.assigned_doctor:
            print(f"Assigned Doctor : {self.assigned_doctor.name}")
        else:
            print(f"No doctor assigned yet!")
    

class Hospital:
    def __init__(self):
        self.doctors = []
        self.patients = []

    def add_doctor(self):
        name = input("Enter doctor name : ")
        age = int(input("Enter doctor's age : "))
        gender = input("Enter doctor gender : ")
        specialization = input("Enter doctor's specialization : ")
        doctor = Doctor(name, age, gender, specialization)
        self.doctors.append(doctor)
        print(f"Doctor {name} added successfully\n")

    def add_patient(self):
        name = input("Enter patient name : ")
        age = int(input("Enter patient's age : "))
        gender = input("Enter patient's gender : ")
        disease = input("Enter patient's disease : ")
        patient = Patient(name, age, gender, disease)
        self.patients.append(patient)
        print(f"Patient {name} added successfully !!")

    def assign_doctor(self):
        if not self.doctors or not self.patients:
            print("Add both doctors and patients first!")
            return

        print("\nList of Doctors:")
        for i, doc in enumerate(self.doctors):
            print(f"{i + 1}. {doc.name} ({doc.specialization})")

        d_index = int(input("Select doctor number: ")) - 1

        print("\nList of Patients:")
        for j, pat in enumerate(self.patients):
            print(f"{j + 1}. {pat.name} ({pat.get_disease()})")

        p_index = int(input("Select patient number: ")) - 1

        self.patients[p_index].assigned_doctor = self.doctors[d_index]
        print(f"Doctor {self.doctors[d_index].name} assigned to {self.patients[p_index].name}.\n")


    def show_all(self):
        print("\n ---- Doctors List ----")
        for doc in self.doctors:
            doc.show_info()
            print()

        print("\n ---- Patients List ----")
        for pat in self.patients:
            pat.show_info()
            print()

    def menu(self):
        while True:
            print("\n--- Hospital Management System ----")
            print("1- Add Doctor")
            print("2- Add Patient")
            print("3- Assign Doctor to Patient")
            print("4- View all details")
            print("5- Exit")

            choice = int(input("Enter your choice = "))

            if choice == 1:
                self.add_doctor()

            elif choice == 2:
                self.add_patient()

            elif choice == 3:
                self.assign_doctor()

            elif choice == 4:
                self.show_all()

            elif choice == 5:
                print("Thank You for using our Hospital Management System\nClosing the program----")
            
            else:
                print("INVALID CHOICE. PLEASE TRY AGAIN")

if __name__ == "__main__":
    hospital = Hospital()
    hospital.menu()






    
    

    