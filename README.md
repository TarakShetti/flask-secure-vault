<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=00B4D8&height=250&section=header&text=Flask%20Secure%20Vault&fontSize=70&fontAlignY=35&desc=Encrypted%20Local%20Credential%20Manager&descAlignY=55&descAlign=50" alt="Header Banner">

<h1>🔒 Flask Secure Vault</h1>

<p>
  <b>A lightweight, brutally efficient, containerized vault for encrypted credential management.</b>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Framework-Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/Storage-Encrypted_SQLite-00B4D8?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
</p>

</div>

---

## 🌌 Overview

The **Secure Vault Application** is a self-hosted, airtight system designed to safely generate, encrypt, and manage user credentials. By leveraging a custom cipher matrix integrated directly into a local SQLite database, it guarantees that your raw passwords never touch the disk in plain text.

---

## ⚡ Core Features

- 🛡️ **Zero-Knowledge Storage**: Credentials are mathematically transformed and encrypted before ever touching the SQLite database.
- 🔑 **Cryptographic Generation**: A built-in 14-character secure password generator.
- 🐳 **Docker-Native Architecture**: Built from the ground up to be deployed instantly across any platform via Docker containers.
- 🖥️ **Minimalist UI**: A lightning-fast, ultra-clean HTML/CSS interface that focuses strictly on utility.

---

## 🐳 Docker Deployment (Recommended)

Running the vault inside Docker requires properly mapping the `/data` volume so your encrypted database persists across container restarts. *A simple `docker build` will not persist your data without these specific mounts!*

### Method A: Using Docker Compose (Easiest)
This will automatically spin up the container and handle the volume mapping defined in `docker-compose.yml`.

1. **Deploy the Vault:**
   ```bash
   docker compose up -d --build
   ```
2. **Access the Interface:**
   Navigate to `http://localhost:5000`

---

### Method B: Using Standard Docker CLI
If you prefer not to use Compose, you must manually mount the data directory to ensure your SQLite database is saved safely on your host machine rather than inside the ephemeral container.

1. **Build the Image:**
   ```bash
   docker build -t flask-secure-vault .
   ```
2. **Run with Persistent Volume:**
   ```bash
   # 1. Create the local data directory first
   mkdir data
   
   # 2. Run the container and map the volume
   docker run -d \
     --name secure-vault \
     -p 5000:5000 \
     -v $(pwd)/data:/app/data \
     --restart unless-stopped \
     flask-secure-vault
   ```

---

## 💻 Local Development (Without Docker)

Want to run the vault bare-metal? Follow these steps:

1. **Initialize Virtual Environment**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ignite the Server**
   ```bash
   python app.py
   ```
   *The vault will automatically spawn the `/data` folder on first launch.*

---

<div align="center">
  <p><i>"Your keys. Your vault. Absolute local control."</i></p>
  <img src="https://capsule-render.vercel.app/api?type=waving&color=00B4D8&height=100&section=footer" width="100%" alt="Footer Banner">
</div>
