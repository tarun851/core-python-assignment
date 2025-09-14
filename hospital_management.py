class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease

    def search_patient(self, disease):
        if disease.lower() == self.disease.lower():
            return self.name
        else:
            return None
n = int(input("Enter total patients: "))
patients = []
for i in range(n):
    print(f"\nEnter details for patient {i + 1}:")
    name = input("Name: ")
    age = int(input("Age: "))
    disease = input("Disease: ")
    p = Patient(name, age, disease)
    patients.append(p)
search_disease = input("\nEnter disease to search: ")

matching = []
for p in patients:
    result = p.search_patient(search_disease)
    if result:
        matching.append(result)

if matching:
    print(f"\nPatients with {search_disease}: {matching}")
else:
    print(f"\nNo patients found with disease: {search_disease}")
