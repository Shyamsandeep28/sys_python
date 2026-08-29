servers = [
    {
        "server_id": "SRV001",
        "hostname": "payment-prod-01",
        "environment": "production",
        "application": "payment-service",
        "status": "running",
        "cpu": 72,
        "memory": 65
    },
    {
        "server_id": "SRV002",
        "hostname": "payment-prod-02",
        "environment": "production",
        "application": "payment-service",
        "status": "running",
        "cpu": 81,
        "memory": 78
    },
    {
        "server_id": "SRV003",
        "hostname": "order-stage-01",
        "environment": "staging",
        "application": "order-service",
        "status": "stopped",
        "cpu": 0,
        "memory": 0
    },
    {
        "server_id": "SRV004",
        "hostname": "user-prod-01",
        "environment": "production",
        "application": "user-service",
        "status": "running",
        "cpu": 55,
        "memory": 62
    }
]

total_servers = len(servers)

running_servers = 0
stopped_servers = 0
production_servers = 0

total_cpu = 0

for server in servers:

    if server["status"] == "running":
        running_servers += 1
        total_cpu += server["cpu"]

    if server["status"] == "stopped":
        stopped_servers += 1

    if server["environment"] == "production":
        production_servers += 1

average_cpu = total_cpu / running_servers

print("========== Infrastructure Summary ==========")
print(f"Total Servers      : {total_servers}")
print(f"Running Servers    : {running_servers}")
print(f"Stopped Servers    : {stopped_servers}")
print(f"Production Servers : {production_servers}")
print(f"Average CPU        : {average_cpu:.2f}%")