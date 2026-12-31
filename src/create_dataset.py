import csv
from pathlib import Path

data = {
"Network": [
"WiFi keeps disconnecting","Internet connection is very slow",
"Cannot connect to office network","VPN connection failed",
"Network printer is unreachable","Unable to access internal website",
"Frequent network connection drops","Office internet is not working",
"Remote desktop connection failed","Cannot connect to company server",
"WiFi signal is weak","Network cable is disconnected",
"Unable to connect to VPN","Internet access stopped working",
"Cannot reach the shared network drive","DNS server is not responding",
"Network connection timed out","Cannot access the intranet",
"Wireless network is unavailable","Server connection keeps dropping",
"Unable to browse websites","Office network is down",
"Cannot connect laptop to WiFi","VPN keeps disconnecting",
"Network authentication failed","Slow connection to company server",
"Unable to access network resources","Ethernet connection not detected",
"Cannot connect to remote network","Internet keeps disconnecting"
],
"Software": [
"Microsoft Excel keeps crashing","Application freezes when opening",
"Unable to install software update","Email application is not responding",
"System displays an application error","Software installation failed",
"Browser closes unexpectedly","Unable to open PDF documents",
"Application performance is very slow","Program shows an unexpected error",
"Microsoft Word is not opening","Excel formula is not calculating",
"Application crashes after login","Software update keeps failing",
"Unable to save document","Browser displays an error message",
"Application is stuck loading","PDF reader is not responding",
"Unable to launch company software","Program closes automatically",
"Outlook keeps freezing","Software installation is incomplete",
"Application shows a runtime error","Unable to update the browser",
"Document editor crashes frequently","Application screen is blank",
"Software license error appeared","Unable to open spreadsheet",
"Program responds very slowly","Application has stopped working"
],
"Access": [
"Forgot my account password","Account is locked",
"Unable to log in to company portal","Need access to shared folder",
"Permission denied when opening files","Multi factor authentication failed",
"New employee needs system access","Cannot access email account",
"User account has been disabled","Request administrator permissions",
"Password reset is not working","Login credentials are rejected",
"Unable to access company dashboard","Access denied to project folder",
"Account authentication failed","Need permission to view reports",
"Cannot sign in to employee portal","User account is inactive",
"Unable to reset password","Request access to finance system",
"Two factor verification is failing","Shared drive permission required",
"Cannot access HR application","Account has been suspended",
"Need access to a restricted folder","Login session keeps expiring",
"Administrator approval is required","Unable to authenticate user",
"Request access for a new employee","Company portal says unauthorized"
],
"Hardware": [
"Laptop will not turn on","Keyboard keys are not working",
"Computer screen is flickering","Mouse is not responding",
"Printer is showing a paper jam","Laptop battery is not charging",
"Monitor has no display","Computer is overheating",
"Printer is not printing","Laptop makes unusual noises",
"Keyboard is typing incorrect characters","Mouse cursor is frozen",
"Desktop computer will not start","Laptop screen is cracked",
"Printer produces blank pages","Monitor keeps turning off",
"Battery drains very quickly","Computer fan is making noise",
"USB port is not working","Laptop charger is damaged",
"Printer is not detected","External monitor has no signal",
"Computer restarts unexpectedly","Laptop touchpad is not working",
"Keyboard is disconnected","Printer paper feed is stuck",
"Desktop power button is not working","Laptop is overheating",
"Monitor displays distorted images","Computer hardware is damaged"
]
}

Path("data").mkdir(exist_ok=True)

with open("data/incidents.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["description", "category"])
    for category, descriptions in data.items():
        for description in descriptions:
            writer.writerow([description, category])

print("Expanded dataset created!")
print("Total incidents:", sum(len(v) for v in data.values()))
