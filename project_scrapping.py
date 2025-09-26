import requests
import csv

url = "https://gujrera.gujarat.gov.in/dashboard/get-district-wise-projectlist/0/0/all/Gandhinagar/all"

response = requests.get(url)
data = response.json()

projects = data.get('data', [])

filename = "gandhinagar_projects.csv"

if projects:
    headers = projects[0].keys()

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(projects)

    print(f"CSV file '{filename}' created successfully.")
else:
    print("No data found in the response.")
