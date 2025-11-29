class Event:
    def __init__(self, name, date, location):
        self.name = name
        self.date = date
        self.location = location

class EventManager:
    def __init__(self):
        self.events = []

    def add_event(self, event):
        self.events.append(event)

    def list_events(self):
        return self.events

def add_event(name, date, location):
    event = Event(name, date, location)
    event_manager.add_event(event)
    print("Event added successfully!")

def view_events():
    events = event_manager.list_events()
    if events:
        for index, event in enumerate(events, start=1):
            print(f"{index}. {event.name} - {event.date} - {event.location}")
    else:
        print("No events found. Please add an event first.")

event_manager = EventManager()

while True:
    print("\n1. Add Event")
    print("2. View Events")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter event name: ")
        date = input("Enter event date: ")
        location = input("Enter event location: ")
        add_event(name, date, location)
    elif choice == '2':
        if not event_manager.list_events():
            print("Please add an event first.")
        else:
            view_events()
    elif choice == '3':
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please try again.")
