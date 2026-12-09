Microsoft Azure waas the tool of choice.
The resources were deployerd in the South Africa Region North due to its proximity to Kenya hence lower latency
Started with creating a resource group named savannah-rg to logically organize the resources
I decided on a resource group since using it makes ifrastructure easier to manage because related resources can be monitored ,configured and eventually deleted together
moved on to virtual network savannah-vnet created to provide network connectivity for the vm
the virtual network uses address space 10.0.0.0/16 and the subnet 10.0.1.0/24, a smaller address range contained within the virtual net
The subnet was configured without the private subnet option because the assignment required a virtual machine that could receive public HTTP traffic through an associated public IP address
Moved on to network security group where i added 2 inbound rules namely allow-ssh and allow-http
allow-ssh prevents connections from just anywhere in the internet but allows from 105.164.128.165/32; my computer's ip address which is the admin 
allow-http allows traffic from any source since the website is meant to be publicly accessed
this rules create a distinction of administrative access and website access
UFW was also configured inside Ubuntu as an additional layer of firewall protection.
VM provisioning followed .Chose Ubuntu server 24.04LTS for OS, Standard B2ats_v2 virtual machine size, authenticated the vm using ssh key.
Vm was accessed with ssh -i ~/.ssh/azure-devops-key azureuser@102.37.18.94
A static public ip named savannah-static-ip was created for the vm(102.37.18.94) to ensure the vm retained a consistent public ip address
Cloud-init was used to automate initial VM configuration through Custom Data.
The startup configuration:
Updated system packages.
Installed Nginx and UFW.
Created a customized HTML landing page.
Enabled and started Nginx.
Configured the Ubuntu firewall.
This reduced manual setup and ensured that the web server was configured during initial provisioning.
The VM was successfully accessed through SSH using:
ssh -i ~/.ssh/azure-devops-key azureuser@102.37.18.94
The following tests were performed:
sudo systemctl status nginx confirmed that Nginx was active and running.
curl http://localhost returned the customized HTML landing page.
External browser access and post-reboot verification were identified as final tests to confirm public accessibility and service persistence.

Challenges
I was not able to use AWS which was my first choice and the tool I was most comfortable with due to an account verification issue
Cost of running the resources. After some research I however realised that the it is being cut from the free credits
AI
Drafting user data and the cloud init script
Time
11:00am-1:40pm

