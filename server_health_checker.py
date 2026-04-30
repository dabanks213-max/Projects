server = [
    {'name': 'web-01', 'region': 'us-east-1', 'cpu': 45, 'running': True},
    {'name': 'web-02', 'region': 'us-east-1', 'cpu': 92, 'running': True},
    {'name': 'db-01', 'region': 'us-west-1', 'cpu': 30, 'running': False},
    {'name': 'db-02', 'region': 'us-west-1', 'cpu': 78, 'running': True},
]

CPU_WARNING_THRESHOLD = 75
CPU_CRITICAL_THRESHOLD = 90 

def check_server_health(server):
    alerts =[]
    if server['running']:
        if server['cpu'] >= CPU_WARNING_THRESHOLD and server['cpu'] < CPU_CRITICAL_THRESHOLD:
            alerts.append(f"{server['name']} CPU usage is high: {server['cpu']}%")
        elif server['cpu'] >=CPU_CRITICAL_THRESHOLD:
            alerts.append(f"{server['name']} CPU usage is critical -alert! {server['cpu']}%")
        else:
            pass
    else:
        alerts.append(f"{server['name']} is DOWN - alert!")
    return alerts

# Use this function to print report to terminal
#def print_report(servers):
#    print("Server Health Report:")
#    for server in servers:
#        alerts = check_server_health(server)
#        if alerts:
#            for alert in alerts:
#                print(alert)
#        else:
#           print(f"{server['name']} is HEALTHY with CPU usage at {server['cpu']}%")
#    print("End of Report.")

#print_report(server)

# use this function to save report to a file
def print_report(servers):
    with open("health_report.txt", "w") as f:
        f.write("Server Health Report:\n")
        for server in servers:
            alerts = check_server_health(server)
            if alerts:
                for alert in alerts:
                    f.write(alert + "\n")
            else:
                f.write(f"{server['name']} is HEALTHY with CPU usage at {server['cpu']}%\n")
        f.write("End of Report.\n")

print_report(server)
