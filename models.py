from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey, Boolean, Text
from sqlalchemy.orm import sessionmaker, relationship, declarative_base, Mapped, mapped_column
from datetime import date

# Database setup
Base = declarative_base()
engine = create_engine('sqlite:///pet_clinic.db')
Session = sessionmaker(bind=engine)
session = Session()


class Owners(Base):
    """Owner model representing pet owners"""
    __tablename__ = 'owners'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # Relationship to pets (one-to-many)
    pets: Mapped[list["Pets"]] = relationship("Pets", back_populates="owner")

    def display(self):
        print(f"--- {self.name} ---")
        print(f"Email: {self.phone}")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
    

class Pets(Base):
    """Pet model representing pets in the clinic"""
    __tablename__ = 'pets'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    species: Mapped[str] = mapped_column(String(50), nullable=False)  # e.g., "Dog", "Cat", "Bird"
    breed: Mapped[str] = mapped_column(String(100), nullable=True)
    age: Mapped[int] = mapped_column(Integer, nullable=True)
    owner_id: Mapped[int] = mapped_column(Integer, ForeignKey('owners.id'), nullable=False)
    
    # Relationships to owners (one-to-many)
    owner: Mapped["Owners"] = relationship("Owners", back_populates="pets")
     # Relationships to appointments (one-to-many)
    appointments: Mapped[list["Appointments"]] = relationship("Appointments", back_populates="pet")
    def display(self):
        print(f"--- {self.name} ---")
        print(f"species: {self.species}")
        print(f"breed: {self.breed}")
        print(f"age: {self.age}")
        print(f"owner_id: {self.owner_id}")

class Vets(Base):
    """Veterinarian model representing clinic veterinarians"""
    __tablename__ = 'vets'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    specialization: Mapped[str] = mapped_column(String(100), nullable=True)  # e.g., "General", "Surgery", "Dermatology"
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    
    # Relationships to appointments (one-to-many)
    appointments: Mapped[list["Appointments"]] = relationship("Appointments", back_populates="vet", )

    def display(self):
        print(f"--- {self.name} ---")
        print(self.species)
        print(self.breed)
        print(self.age)
        print(self.owner_id)

class Appointments(Base):
    """Appointment model representing pet appointments with veterinarians"""
    __tablename__ = 'appointments'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    pet_id: Mapped[int] = mapped_column(Integer, ForeignKey('pets.id'), nullable=False)
    veterinarian_id: Mapped[int] = mapped_column(Integer, ForeignKey('vets.id'), nullable=False)
    appointment_date: Mapped[date] = mapped_column(Date, nullable=False)
    notes: Mapped[str] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="Scheduled", nullable=False)  # "Scheduled", "Completed", "Cancelled"
    
    # Relationships
    pet: Mapped["Pets"] = relationship("Pets", back_populates="appointments")
    vet: Mapped["Vets"] = relationship("Vets", back_populates="appointments")

    def display(self):
        print("Appointment Id: ", self.id)
        print("Date: ",self.appointment_date)
        print("Vet: ", self.vet.display())
        print("Notes: ", self.notes)
        print("Status: ", self.status)

Base.metadata.create_all(engine)

# vet1 = Vets(name="Dr. Dizzy", specialization="Anesthesiologist", email="dylank1@clinic.com")
# vet2 = Vets(name="Dr. James Brown", specialization="Surgery", email="james.brown1@clinic.com")
# vet3 = Vets(name="Dr. Lisa Garcia", specialization="Dermatology", email="lisa.garcia1@clinic.com")
# vet4 = Vets(name="Dr. Emily Wilson", specialization="General", email="emily.wilson1@clinic.com")

# session.add_all([vet1,vet2,vet3,vet4])
# session.commit()

# owner1 = Owners(name = 'Eric Chang', phone = '847-571-9888', email = 'ericz@gmail.com', password = '1234')
# owner2 = Owners(name = 'Sarah Z', phone = '847-571-9889', email = 'sarahz@gmail.com', password = '1234')
# owner3 = Owners(name = 'Sherri L', phone = '847-571-9880', email = 'sherril@gmail.com', password = '1234')
# session.add_all([owner1,owner2, owner3])
# session.commit()

# pet1 = Pets(name = 'boot', species = 'dog', breed = 'German Shepherd', age = 2, owner_id = '3')
# pet2 = Pets(name = 'Mochi', species = 'dog', breed = 'French Bulldog', age = 3, owner_id = '2')
# pet3 = Pets(name = 'Peanut', species = 'cat', breed = 'Persian', age = 5, owner_id = '4')
# pet4 = Pets(name = 'Coco', species = 'cat', breed = 'Maine Coon', age = 1, owner_id = '2')
# pet5 = Pets(name = 'Nibbles', species = 'bird', breed = 'Budgerigar', age = 3, owner_id = '3')
# pet6 = Pets(name = 'Bella', species = 'bird', breed = 'canary', age = 8, owner_id = '4')

# session.add_all([pet1,pet2,pet3,pet4,pet5,pet6])
# session.commit()

# appointment1 = Appointments(pet_id = 1, veterinarian_id = 2, appointment_date = date(2025, 8, 23), notes = "Skin rashes")
# appointment2 = Appointments(pet_id = 1, veterinarian_id = 3, appointment_date = date(2025, 8, 23), notes = "Skin rashes")
# appointment3 = Appointments(pet_id = 2, veterinarian_id = 2, appointment_date = date(2025, 8, 24), notes = "Skin rashes")
# appointment4 = Appointments(pet_id = 3, veterinarian_id = 2, appointment_date = date(2025, 8, 24), notes = "Skin rashes")

# session.add_all([appointment1,appointment2,appointment3,appointment4])
# session.commit()
