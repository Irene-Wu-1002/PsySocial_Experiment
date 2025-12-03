# Quick Deploy to Website (5 Minutes)

## Fastest Method: Streamlit Cloud

### 1. Push to GitHub (2 min)
```bash
# If you haven't initialized git yet:
git init
git add .
git commit -m "Ready for deployment"

# Create a new repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### 2. Deploy on Streamlit Cloud (2 min)
1. Go to: https://share.streamlit.io
2. Sign in with GitHub
3. Click "New app"
4. Select your repo → branch: `main` → file: `main.py`
5. Click "Deploy"

### 3. Add API Key (1 min)
1. In your app dashboard → Settings (⚙️)
2. Go to "Secrets" tab
3. Paste this:
   ```toml
   OPENAI_API_KEY = "sk-your-actual-key-here"
   ```
4. Save → App auto-redeploys

### ✅ Done!
Your website is live at: `https://YOUR_APP_NAME.streamlit.app`

Share this link with participants!

---

## Troubleshooting

**App won't start?**
- Check that `requirements.txt` is correct
- Verify API key is set in Secrets

**Can't see the app?**
- Wait 1-2 minutes for deployment to complete
- Check the logs in Streamlit Cloud dashboard

**Need help?** See `DEPLOYMENT.md` for detailed instructions.

