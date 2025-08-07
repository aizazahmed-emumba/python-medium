


"""
Advanced Python Programming Assignment
Author: Senior Developer Implementation
Date: August 7, 2025

This module contains implementations for:
1. Fibonacci sequence generation
2. Word frequency analysis
3. Data validation utilities
4. File handling (CSV processing and address book)
"""

import re
import csv
import json
import os
from typing import List, Dict, Union, Any, Optional
from pathlib import Path
from collections import Counter
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class FibonacciGenerator:
    
    @staticmethod
    def generate_sequence(n: int) -> List[int]:
        if n < 0:
            raise ValueError("Number of terms cannot be negative")
        
        if n == 0:
            return []
        elif n == 1:
            return [0]
        elif n == 2:
            return [0, 1]

        fib_sequence = [0, 1]
        for i in range(2, n):
            next_value = fib_sequence[i - 1] + fib_sequence[i - 2]
            fib_sequence.append(next_value)
        
        return fib_sequence


class WordFrequencyAnalyzer:
    
    def __init__(self, case_sensitive: bool = False):

        self.case_sensitive = case_sensitive
    
    def read_text_file(self, file_path: str) -> str:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except FileNotFoundError:
            logger.error(f"File not found: {file_path}")
            raise
        except IOError as e:
            logger.error(f"Error reading file {file_path}: {e}")
            raise
    
    def clean_text(self, text: str) -> List[str]:
        # Remove punctuation and split into words
        words = re.findall(r'\b\w+\b', text)
        
        if not self.case_sensitive:
            words = [word.lower() for word in words]
        
        return words
    
    def count_word_frequency(self, text: str) -> Dict[str, int]:
        words = self.clean_text(text)
        return dict(Counter(words))
    
    def analyze_file(self, file_path: str) -> Dict[str, int]:
        try:
            text = self.read_text_file(file_path)
            return self.count_word_frequency(text)
        except Exception as e:
            logger.error(f"Error analyzing file {file_path}: {e}")
            return {}
    
    def create_sample_file(self, file_path: str = "sample_text.txt"):
        sample_text = "This is a test. This is only a test."
        try:
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(sample_text)
            logger.info(f"Sample file created: {file_path}")
        except IOError as e:
            logger.error(f"Error creating sample file: {e}")


class DataValidator:
    
    @staticmethod
    def validate_integer(value: str) -> bool:
        try:
            int(value)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_float(value: str) -> bool:
        try:
            float(value)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_email(value: str) -> bool:

        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(email_pattern, value))
    
    @staticmethod
    def validate_phone(value: str) -> bool:
        phone_pattern = r'^[\+]?[1-9][\d]{0,15}$|^[\d\-\s\(\)]{10,}$'
        return bool(re.match(phone_pattern, value.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')))
    
    @classmethod
    def validate_data(cls, value: str, data_type: str) -> bool:
        validators = {
            'integer': cls.validate_integer,
            'float': cls.validate_float,
            'email': cls.validate_email,
            'phone': cls.validate_phone
        }
        
        validator = validators.get(data_type.lower())
        if validator:
            return validator(value)
        else:
            logger.warning(f"Unknown data type: {data_type}")
            return False


class StudentGradeProcessor:
    
    def __init__(self):
        pass
    
    def read_csv_file(self, file_path: str) -> List[Dict[str, Any]]:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                return list(reader)
        except FileNotFoundError:
            logger.error(f"CSV file not found: {file_path}")
            return []
        except Exception as e:
            logger.error(f"Error reading CSV file: {e}")
            return []
    
    def calculate_average_grades(self, students_data: List[Dict[str, Any]]) -> Dict[str, float]:
        averages = {}
        
        for student in students_data:
            name = student.get('Name', 'Unknown')
            grades = []
            
            # Extract numeric grades from the student record
            for key, value in student.items():
                if key.lower() != 'name' and value:
                    try:
                        grade = float(value)
                        grades.append(grade)
                    except ValueError:
                        continue
            
            if grades:
                averages[name] = round(sum(grades) / len(grades), 2)
            else:
                averages[name] = 0.0
        
        return averages
    
    def process_student_file(self, file_path: str) -> None:
        students_data = self.read_csv_file(file_path)
        if not students_data:
            print("No student data found.")
            return
        
        averages = self.calculate_average_grades(students_data)
        
        print("\n--- Student Average Grades ---")
        for name, average in averages.items():
            print(f"{name}: {average}")
    
    def create_sample_csv(self, file_path: str = "students.csv"):
        sample_data = [
            ['Name', 'Math', 'Science', 'English', 'History'],
            ['Alice Johnson', '85', '92', '78', '88'],
            ['Bob Smith', '76', '81', '85', '79'],
            ['Carol Davis', '93', '89', '91', '94'],
            ['David Wilson', '68', '74', '72', '70']
        ]
        
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(sample_data)
            logger.info(f"Sample CSV file created: {file_path}")
        except Exception as e:
            logger.error(f"Error creating sample CSV file: {e}")


class AddressBook:
 
    
    def __init__(self, file_path: str = "address_book.json"):

        self.file_path = file_path
        self.contacts = self.load_contacts()
    
    def load_contacts(self) -> Dict[str, Dict[str, str]]:
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, 'r', encoding='utf-8') as file:
                    return json.load(file)
            return {}
        except Exception as e:
            logger.error(f"Error loading contacts: {e}")
            return {}
    
    def save_contacts(self) -> bool:

        try:
            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(self.contacts, file, indent=2)
            return True
        except Exception as e:
            logger.error(f"Error saving contacts: {e}")
            return False
    
    def add_contact(self, name: str, phone: str, email: str = "", address: str = "") -> bool:
        if not name or not phone:
            logger.warning("Name and phone are required fields")
            return False
        
        # Validate phone and email if provided
        if not DataValidator.validate_phone(phone):
            logger.warning(f"Invalid phone number: {phone}")
            return False
        
        if email and not DataValidator.validate_email(email):
            logger.warning(f"Invalid email address: {email}")
            return False
        
        self.contacts[name.lower()] = {
            'name': name,
            'phone': phone,
            'email': email,
            'address': address
        }
        
        return self.save_contacts()
    
    def search_contact(self, search_term: str) -> Optional[Dict[str, str]]:
        return self.contacts.get(search_term.lower())
    
    def update_contact(self, name: str, **kwargs) -> bool:

        contact = self.search_contact(name)
        if not contact:
            logger.warning(f"Contact not found: {name}")
            return False
        
        for key, value in kwargs.items():
            if key in ['phone', 'email', 'address'] and value:
                contact[key] = value
        
        return self.save_contacts()
    
    def delete_contact(self, name: str) -> bool:
        if name.lower() in self.contacts:
            del self.contacts[name.lower()]
            return self.save_contacts()
        return False
    
    def list_all_contacts(self) -> None:
        """Print all contacts in the address book."""
        if not self.contacts:
            print("No contacts found.")
            return
        
        print("\n--- Address Book ---")
        for contact in self.contacts.values():
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            if contact['email']:
                print(f"Email: {contact['email']}")
            if contact['address']:
                print(f"Address: {contact['address']}")
            print("-" * 30)
    
    def interactive_menu(self) -> None:
        """Run an interactive menu for the address book."""
        while True:
            print("\n--- Address Book Menu ---")
            print("1. Add Contact")
            print("2. Search Contact")
            print("3. Update Contact")
            print("4. Delete Contact")
            print("5. List All Contacts")
            print("6. Exit")
            
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                name = input("Enter name: ").strip()
                phone = input("Enter phone: ").strip()
                email = input("Enter email (optional): ").strip()
                address = input("Enter address (optional): ").strip()
                
                if self.add_contact(name, phone, email, address):
                    print("Contact added successfully!")
                else:
                    print("Failed to add contact.")
            
            elif choice == '2':
                name = input("Enter name to search: ").strip()
                contact = self.search_contact(name)
                if contact:
                    print(f"\nContact found:")
                    print(f"Name: {contact['name']}")
                    print(f"Phone: {contact['phone']}")
                    if contact['email']:
                        print(f"Email: {contact['email']}")
                    if contact['address']:
                        print(f"Address: {contact['address']}")
                else:
                    print("Contact not found.")
            
            elif choice == '3':
                name = input("Enter name to update: ").strip()
                if self.search_contact(name):
                    phone = input("Enter new phone (or press Enter to skip): ").strip()
                    email = input("Enter new email (or press Enter to skip): ").strip()
                    address = input("Enter new address (or press Enter to skip): ").strip()
                    
                    updates = {}
                    if phone: updates['phone'] = phone
                    if email: updates['email'] = email
                    if address: updates['address'] = address
                    
                    if self.update_contact(name, **updates):
                        print("Contact updated successfully!")
                    else:
                        print("Failed to update contact.")
                else:
                    print("Contact not found.")
            
            elif choice == '4':
                name = input("Enter name to delete: ").strip()
                if self.delete_contact(name):
                    print("Contact deleted successfully!")
                else:
                    print("Contact not found.")
            
            elif choice == '5':
                self.list_all_contacts()
            
            elif choice == '6':
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice. Please try again.")


def demonstrate_all_features():
    """Demonstrate all implemented features."""
    print("=== Python Programming Assignment Demonstration ===\n")
    
    print("1. Fibonacci Sequence Generation:")
    fib_gen = FibonacciGenerator()
    fib_result = fib_gen.generate_sequence(8)
    print(f"First 8 Fibonacci numbers: {fib_result}\n")
    
    print("2. Word Frequency Analysis:")
    word_analyzer = WordFrequencyAnalyzer()
    word_analyzer.create_sample_file()
    frequency_result = word_analyzer.analyze_file("sample_text.txt")
    print(f"Word frequencies: {frequency_result}\n")
    
    print("3. Data Validation:")
    validator = DataValidator()
    test_cases = [
        ("5", "integer"),
        ("3.14", "float"),
        ("user@example.com", "email"),
        ("555-1212", "phone")
    ]
    
    for value, data_type in test_cases:
        result = validator.validate_data(value, data_type)
        print(f"validate_data('{value}', '{data_type}') = {result}")
    print()
    
    # 4. Student Grade Processing
    print("4. Student Grade Processing:")
    grade_processor = StudentGradeProcessor()
    grade_processor.create_sample_csv()
    grade_processor.process_student_file("students.csv")
    print()
    
    # 5. Address Book Demo
    print("5. Address Book Demonstration:")
    address_book = AddressBook()
    
    # Add sample contacts
    address_book.add_contact("Alice", "555-1212", "alice@example.com", "123 Main St")
    address_book.add_contact("Bob", "555-3434", "bob@example.com", "456 Oak Ave")
    
    # Search for Alice
    print("Searching for 'Alice':")
    alice_contact = address_book.search_contact("Alice")
    if alice_contact:
        print(f"Found: {alice_contact['name']} - {alice_contact['phone']}")
    
    print("\nAll contacts:")
    address_book.list_all_contacts()


if __name__ == "__main__":

    # Demonstrate all features
    demonstrate_all_features()
    
    # Uncomment the line below to run the interactive address book
    AddressBook().interactive_menu()
