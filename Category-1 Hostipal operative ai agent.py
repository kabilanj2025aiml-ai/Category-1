import heapq
import random

class Patient:
    def __init__(self, name, age, oxygen, heart_rate, bp, injury):
        self.name = name
        self.age = age
        self.oxygen = oxygen
        self.heart_rate = heart_rate
        self.bp = bp
        self.injury = injury
        self.score = self.calculate_score()

    def calculate_score(self):
        score = 0

        if self.oxygen < 85:
            score += 40
        elif self.oxygen < 92:
            score += 20

        if self.heart_rate > 120:
            score += 25
        elif self.heart_rate > 100:
            score += 15

        if self.bp < 90:
            score += 20

        if self.injury == "High":
            score += 30
        elif self.injury == "Medium":
            score += 15

        if self.age > 60:
            score += 10

        return score

    def __lt__(self, other):
        return self.score > other.score


class HospitalAgent:

    def __init__(self):

        self.queue = []

        self.icu_beds = 3
        self.general_beds = 5

        self.doctors = {
            "Dr. Smith": True,
            "Dr. Meena": True,
            "Dr. John": True,
            "Dr. Ravi": True
        }

        self.medicines = {
            "Oxygen": 20,
            "Painkiller": 30,
            "Antibiotic": 25
        }

        self.stats = {
            "ICU":0,
            "General":0,
            "Home":0
        }

    def add_patient(self, patient):
        heapq.heappush(self.queue, patient)

    def assign_doctor(self):

        for doctor in self.doctors:
            if self.doctors[doctor]:
                self.doctors[doctor] = False
                return doctor

        return None

    def release_doctors(self):

        for doctor in self.doctors:
            self.doctors[doctor] = True

    def utility(self, patient):

        utility = patient.score

        if self.icu_beds == 0:
            utility -= 20

        if self.general_beds == 0:
            utility -= 10

        return utility

    def treat(self):

        while self.queue:

            patient = heapq.heappop(self.queue)

            print("\n==============================")
            print("Patient :", patient.name)
            print("==============================")

            print("Age :", patient.age)
            print("Oxygen :", patient.oxygen)
            print("Heart Rate :", patient.heart_rate)
            print("Blood Pressure :", patient.bp)
            print("Injury :", patient.injury)
            print("Severity Score :", patient.score)

            doctor = self.assign_doctor()

            if doctor is None:
                print("No Doctor Available")
                self.release_doctors()
                doctor = self.assign_doctor()

            utility = self.utility(patient)

            if utility >= 70 and self.icu_beds > 0:

                self.icu_beds -= 1
                self.stats["ICU"] += 1

                print("\nDecision : ICU")
                print("Doctor :", doctor)

                if self.medicines["Oxygen"] > 0:
                    self.medicines["Oxygen"] -= 1

            elif utility >= 35 and self.general_beds > 0:

                self.general_beds -= 1
                self.stats["General"] += 1

                print("\nDecision : General Ward")
                print("Doctor :", doctor)

                if self.medicines["Painkiller"] > 0:
                    self.medicines["Painkiller"] -= 1

            else:

                self.stats["Home"] += 1

                print("\nDecision : Home Care")
                print("Doctor :", doctor)

                if self.medicines["Antibiotic"] > 0:
                    self.medicines["Antibiotic"] -= 1

            print("Utility Score :", utility)

            print("\nResources Left")
            print("ICU Beds :", self.icu_beds)
            print("General Beds :", self.general_beds)

            print("Medicines")
            print(self.medicines)

            self.release_doctors()

    def report(self):

        print("\n========== HOSPITAL REPORT ==========")
        print("ICU Patients :", self.stats["ICU"])
        print("General Ward :", self.stats["General"])
        print("Home Care :", self.stats["Home"])

        print("\nRemaining Medicines")
        for m in self.medicines:
            print(m, ":", self.medicines[m])

        print("\nRemaining Beds")
        print("ICU :", self.icu_beds)
        print("General :", self.general_beds)


hospital = HospitalAgent()

names = ["Ravi","Priya","Arun","Divya","Karthik",
         "Meena","Vijay","Sneha","Rahul","Anitha"]

injuries = ["Low","Medium","High"]

for name in names:

    age = random.randint(18,80)
    oxygen = random.randint(75,100)
    hr = random.randint(70,150)
    bp = random.randint(80,140)
    injury = random.choice(injuries)

    p = Patient(name, age, oxygen, hr, bp, injury)

    hospital.add_patient(p)

hospital.treat()

hospital.report()
