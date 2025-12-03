# Deployment Guide: Streamlit Experiment to Website

This guide will help you deploy your Streamlit experiment to a public website.

## Option 1: Streamlit Cloud (Recommended - Easiest & Free)

Streamlit Cloud is the easiest way to deploy your app. It's free and takes just a few minutes.

### Step 1: Prepare Your Code

1. **Create a GitHub repository** (if you haven't already):
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Push to GitHub**:
   - Create a new repository on GitHub
   - Push your code:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. **Go to [share.streamlit.io](https://share.streamlit.io)**
2. **Sign in** with your GitHub account
3. **Click "New app"**
4. **Select your repository** and branch
5. **Set the main file path**: `main.py`
6. **Click "Deploy"**

### Step 3: Configure Secrets (API Key)

1. In your Streamlit Cloud app dashboard, click **"Settings"** (⚙️ icon)
2. Go to **"Secrets"** tab
3. Add your OpenAI API key:
   ```toml
   OPENAI_API_KEY = "your-actual-api-key-here"
   ```
4. Click **"Save"** - the app will automatically redeploy

### Step 4: Access Your Website

Your app will be live at: `https://YOUR_APP_NAME.streamlit.app`

**That's it!** Your experiment is now accessible to anyone with the link.

---

## Option 2: Other Cloud Platforms

### Heroku

1. **Install Heroku CLI** and login
2. **Create `Procfile`**:
   ```
   web: streamlit run main.py --server.port=$PORT --server.address=0.0.0.0
   ```
3. **Create `setup.sh`**:
   ```bash
   mkdir -p ~/.streamlit/
   echo "\
   [server]\n\
   headless = true\n\
   port = $PORT\n\
   enableCORS = false\n\
   " > ~/.streamlit/config.toml
   ```
4. **Deploy**:
   ```bash
   heroku create your-app-name
   heroku config:set OPENAI_API_KEY=your-key-here
   git push heroku main
   ```

### AWS EC2 / DigitalOcean / Linode

1. **Set up a Linux server** (Ubuntu recommended)
2. **Install dependencies**:
   ```bash
   sudo apt update
   sudo apt install python3-pip
   pip3 install streamlit openai
   ```
3. **Run with nohup**:
   ```bash
   nohup streamlit run main.py --server.port 8501 --server.address 0.0.0.0 &
   ```
4. **Configure firewall** to allow port 8501
5. **Set up domain** (optional) with nginx reverse proxy

### Docker Deployment

1. **Create `Dockerfile`**:
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 8501
   CMD ["streamlit", "run", "main.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```
2. **Build and run**:
   ```bash
   docker build -t experiment-app .
   docker run -p 8501:8501 -e OPENAI_API_KEY=your-key experiment-app
   ```

---

## Important Notes for Production

### 1. Security
- ✅ **Never commit API keys** to GitHub
- ✅ Use Streamlit secrets or environment variables
- ✅ Add `experiment_data.csv` to `.gitignore` if it contains sensitive data

### 2. Data Storage
- For production, consider using:
  - **Google Sheets API** (instead of CSV)
  - **Database** (PostgreSQL, MySQL)
  - **Cloud storage** (AWS S3, Google Cloud Storage)

### 3. Performance
- Streamlit Cloud free tier has usage limits
- For high traffic, consider paid tiers or other platforms

### 4. Custom Domain
- Streamlit Cloud: Not available on free tier
- Other platforms: Configure DNS to point to your server

---

## Quick Start Checklist

- [ ] Code is on GitHub
- [ ] `requirements.txt` is up to date
- [ ] `.gitignore` excludes sensitive files
- [ ] API key is configured via secrets (not hardcoded)
- [ ] Test locally before deploying
- [ ] Deploy to Streamlit Cloud
- [ ] Test the live website
- [ ] Share the link with participants!

---

## Need Help?

- Streamlit Cloud Docs: https://docs.streamlit.io/streamlit-community-cloud
- Streamlit Forum: https://discuss.streamlit.io

