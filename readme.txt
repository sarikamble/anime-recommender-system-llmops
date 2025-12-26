anime-recommender/
│
├── .env
├── requirements.txt
├── app.py                 # Streamlit app
├── config.py              # env + model config
├── utils.py               # logger + exception
├── data_pipeline.py       # data loading + vector store build
├── recommender.py         # prompt + recommender logic
├── data/
│   └── anime_with_synopsis.csv
└── chroma_db/             # vector store (auto-created)

create a dockerfile for installing dependencies
on command prompt, please use below command to build the image.

docker version
docker info
docker build -t anime-recommender .
docker run -p 8501:8501 anime-recommender

________________

Login to GCP console
search for VM instances
Create VM instance
left - OS and storage -> Ubuntu -> 

Operating system
Ubuntu
Version 
Ubuntu 24.04 LTS
x86/64, amd64 noble image built on 2025-12-17
Boot disk type 
Balanced persistent disk
Size (GB) 
150
Provision between 10 and 65536 GB

Networking ->  Networking
Firewall 
Select firewall rules to allow specific network traffic from the Internet. Firewall rules will only be applied when an instance is created.


Allow HTTP traffic

Allow HTTPS traffic

Allow Load Balancer Health Checks

_________________________________________

GCP -> VM instance -> SSH connect
On SSH command, please install docker using below command

# Add Docker's official GPG key:
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Add the repository to Apt sources:
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Signed-By: /etc/apt/keyrings/docker.asc
EOF

sudo apt update


*****************************************


then give below command 

sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

sudo docker run hello-world


# These commands are given on below website

https://docs.docker.com/engine/install/ubuntu/

If you don't want to use sudo again and again before docker, please go to post-installation
steps for Linux.

https://docs.docker.com/engine/install/linux-postinstall/

Give below commands.

1. Create the docker group.
 sudo groupadd docker

2.Add your user to the docker group.
 sudo usermod -aG docker $USER

3. Log out and log back in so that your group membership is re-evaluated.
newgrp docker

4. Verify that you can run docker commands without sudo.
docker run hello-world


_____________________________

Configure Docker to start on boot with systemd

sudo systemctl enable docker.service
sudo systemctl enable containerd.service
_____________________________

Now search for Minikube on google.
Minikube is a tool that lets you run Kubernetes locally on your laptop.

https://minikube.sigs.k8s.io/docs/start/?arch=%2Flinux%2Fx86-64%2Fstable%2Fbinary+download

Operating System : Linux
Architecture : X86-64
Release Type : Stable
Installer Type : Binary download

commands to run on SSH on GCP VM
curl -LO https://github.com/kubernetes/minikube/releases/latest/download/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube && rm minikube-linux-amd64

Start minikube cluster
minikube start

_____________________________

Install Kubectl
https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/

curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"

Validate the binary (optional)
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl.sha256"
echo "$(cat kubectl.sha256)  kubectl" | sha256sum --check

If valid, the output is:
kubectl: OK
If the check fails, sha256 exits with nonzero status and prints output similar to:
kubectl: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match

3. Install kubectl
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl

4. to test
kubectl version --client   OR
kubectl version --client --output=yaml

OR
Install using other package management
Snap
Homebrew
If you are on Ubuntu or another Linux distribution that supports the snap package manager, kubectl is available as a snap application.
sudo snap install kubectl --classic
kubectl version --client

_________________________________________
code versioning using github:

.gitignore 
give .env and other files which you don't want to be copied over to github
on command prompt give
-- git init
