import copyacross
import yaml

# Build a sync configuration in Python
config = {
    "sync_direction": "one-way",       # "one-way" or "both"
    "log_config": True,                 # Show logs for actions and exceptions
    "parallel": 4,                      # Number of parallel transfers
    "ssh_key": None,                     # Optional SSH key; None to use password
    "sources": [
        {"path": "/home/user/files/", "type": "folder", "host": None}  # Local source
    ],
    "destinations": [
        {"path": "/remote/user/files", "type": "folder", "host": "user@192.168.0.100"}  # Remote destination
    ]
}

# Save the config to a temporary YAML file
with open("temp_config.yaml", "w") as f:
    yaml.safe_dump(config, f)

# Run copyacross using the generated config
copyacross.sync("temp_config.yaml")
