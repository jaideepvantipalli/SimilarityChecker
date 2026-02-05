# Quick Deployment Reference

## Backend (Render)

**Build Command:**
```bash
pip install -r backend/requirements.txt && python -m nltk.downloader punkt stopwords
```

**Start Command:**
```bash
gunicorn -w 4 -b 0.0.0.0:$PORT backend.app:app
```

**Environment Variables:**
- `PYTHON_VERSION`: `3.11.0`
- `ALLOWED_ORIGINS`: Your Vercel URL (e.g., `https://your-app.vercel.app`)

**Health Check Path:**
```
/api/health
```

---

## Frontend (Vercel)

**Root Directory:**
```
frontend
```

**Build Command:**
```bash
npm run build
```

**Output Directory:**
```
dist
```

**Environment Variables:**
- `VITE_API_URL`: Your Render backend URL (e.g., `https://your-backend.onrender.com`)

---

## Deployment Order

1. ✅ Deploy **Backend** to Render first
2. ✅ Get Render URL
3. ✅ Deploy **Frontend** to Vercel with Render URL in environment variable
4. ✅ Get Vercel URL
5. ✅ Update Render's `ALLOWED_ORIGINS` with Vercel URL

---

See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for detailed instructions.
