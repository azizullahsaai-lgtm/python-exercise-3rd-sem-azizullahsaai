import json
import os

CONFIG_FILE = "config.json"

# Reasonable default configuration
default_config = {
    "application_name": "Student Management System",
    "version": "1.0.0",
    "settings": {
        "max_students": 50,
        "allow_registration": True,
        "allow_course_drop": True
    }
}


# Load configuration when the program starts
if os.path.exists(CONFIG_FILE):
    with open(CONFIG_FILE, "r") as file:
        config = json.load(file)
else:
    print("Configuration file not found.")
    print("Using default configuration.")

    config = default_config

    # Create the missing configuration file
    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file, indent=4)


# Read configuration
print("Application:", config["application_name"])
print("Version:", config["version"])


# Read nested settings
settings = config["settings"]

print("Maximum students:", settings["max_students"])
print("Registration allowed:", settings["allow_registration"])
print("Course drop allowed:", settings["allow_course_drop"])


# Modify one setting in memory
config["settings"]["max_students"] = 100


# Write updated configuration back to JSON
with open(CONFIG_FILE, "w") as file:
    json.dump(config, file, indent=4)


print("Configuration updated successfully.")
