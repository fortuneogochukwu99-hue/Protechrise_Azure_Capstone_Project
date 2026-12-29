# Protech_Rise Azure Capstone Project Submission
## Project Overview
- **Student:** Chigozie Fortune Ogochukwu
- **Resource Group:** 'rg-protech-capstone-project'


---

## Task Results and Evidence

### Task 1: Clone and Azure Sign-in
-**Status:** Done
-**Summary:** I cloned the repository on my Vscode terminal using ' git clone <github repo url>'

-**CLI Command:**
'az login --tenant <tenant,id>' 

  ![Task 1 Subscription evidence](Protech_Capstone-project-Subscription-task1.png)

  ### Task 2: Create and Tag Resource group
  -**Status:** Done
  **Summary:** I created a resource group named "rg-protech-capstone-project" using a CLI command and I also added tags of owner- Fortune and CostCenter -Dev

  
  **CLI Command:**
  
  
"az group create --name rg-protech-capstone-project --location swedencentral --tags Owner=Fortune CostCenter=Dev"
![Task 2 resource group evidence](Protech-capstone-resourcegroup.png)

### Task 3: Deploy a Linux virtual machine

-**Status:** Done

**Summary:** I logged into my azure portal and first created a virtual network called "vnet-protech-capstone" then I went back to the homepage and created a virtual machine called "Vm-protech-capstone" . I used password authentication instead of SSH public key and used the vnet I created earlier as the virtual network instead of the default there. All resources were provisioned within the resource group created earlier


![Task 3 virtual machine overview page](protech-capstone-VM(overview).png)


![Task 3 virtual machine redacted inside page](protech-capstone-VM(inside).png)

### Task 4: Inspect the VM network
**Status:** Done

**Summary:** The Virtual machine "Vm-protech-capstone" connects to Azure cloud via the primary NIC IP address which is a subnet of the virtual network "vnet-protech-capstone".An NSG is also created within the VM to act as a firewall to inbound and outbound traffic. I deleted the SSH port 22 in order to block internet access as stipulated with a screenshot confirming it below.

![Task 4 VM inspection](protech-capstone-task04.png)


### Task 5: Store a file in private blob storage
**Status:** Done

**Summary:** I created a storage account named "blobstoragetask05" and I made sure the "enable anonymous access" was not enabled. After provisioning, I navigated to the configuration settings to make sure everything was in private. I also navigated to 'Data storage' and under containers, I created a blob container and made sure it wasn't enabling anonymous access. I uploaded a Zohocrm.png document into it. I tested authorized access by trying to download it which proved successful then I copied the URL and opened in an incognito tab to test the anonymous access . Screenshots are displayed below

![Task 5 Authorized download](protech-capstone-blob-task05.png)

![Task 5 denied access](protech-capstone-deny-task05.png)


### Task 6: Deploy the sample web app
**Status:** Done

**Summary:** I created a web app under the Azure web app service. It is named "capstone-webapp". Next, I uploaded a flask code on a file named "app.py" on my VScode then committed it to my github repo. I now navigated to deployment center within my Web app environment and under the Settings section ,I successfully connected my github and with this, I can successfully deploy my flask app code on azure.I successfully tested if the web app by copuing the default domain address and testing it in an incognito tab . Screenshots are shown below

![Task 6 flask app running](protech-capstone-webapp-task06.png)

![Task 6 health status](protech-capstone-health-task06.png)


### Task 7:View Metrics and create an alert
**Status:** Done
**Summary:** I navigated to monitoring section of one of the resources in my resource group which is the virtual machine .I clicked on the metrics part and viewed the performance of the VM. I also created an alert rule named "alert-webapp-protech-capstone" with fixed guidelines .Screenshots are shown below

![evidence for task 7](protech-capstone-task07-metric.png)
![evidence for task7](protech-capstone-correctalert.png)

### Task 8 : Troubleshoot and retest
**Status:** Done
**Summary:** In this section, I encountered a problem 'symptom' in which I was receiving a 404 error when I provisioned a web app. The screenshot is displayed below

![evidence for task 8](protech-capstone-troubleshoot.png)

I had to go back to my "app.py" file and CHECK my code . I finally detected the CAUSE which was the fact that I didn't create a flask route in the code and that my code wasnt properly deployed within my Azure portal meaning my github wasn't linked with my azure portal. I corrected  that and the result is shown below

![evidence for task8](protech-capstone-health-task06.png)

### Task 9: Backup one Workload
**Status:** Done
**Summary:** In this section,I used a linux VM as my workload . I created a Backup and after that I clicked on the "Backup now" to trigger the backup. A restore point was created named "AzureBackup-2026..."

**Answer:** The recovery point as shown in the screenshot below is an Os disk and data at the time of the backup.I would verify a restored backup by creating another resource group and provisioning this backup within that newly created resource group. If it works , then its a success. 

![evidence for task 9](protech-capstone-task9.png)

### Task 10: Architectural Diagram
![evidence for task 10](protech-capstone-task10.png)
  
