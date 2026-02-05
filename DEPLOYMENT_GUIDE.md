# Deployment Guide: Vercel + Render

This guide will walk you through deploying your Text Similarity Checker application with the frontend on **Vercel** and the backend on **Render**.

## 📋 Prerequisites

- GitHub account
- Vercel account (sign up at [vercel.com](https://vercel.com))
- Render account (sign up at [render.com](https://render.com))
- Your code pushed to a GitHub repository

---

## 🚀 Part 1: Deploy Backend to Render

### Step 1: Push Your Code to GitHub

If you haven't already, push your code to GitHub:

```bash
git add .
git commit -m "Add deployment configuration"
git push origin main
```

### Step 2: Create a New Web Service on Render

1. Go to [Render Dashboard](https://dashboard.render.com/)
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository
4. Select your `SimilarityChecker` repository

### Step 3: Configure the Web Service

Fill in the following settings:

| Setting | Value |
|---------|-------|
| **Name** | `similarity-checker-backend` (or your preferred name) |
| **Region** | Choose closest to your users |
| **Branch** | `main` |
| **Root Directory** | Leave empty |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r backend/requirements.txt && python -m nltk.downloader punkt stopwords` |
| **Start Command** | `gunicorn -w 4 -b 0.0.0.0:$PORT backend.app:app` |

### Step 4: Add Environment Variables

In the **Environment Variables** section, add:

| Key | Value |
|-----|-------|
| `PYTHON_VERSION` | `3.11.0` |
| `ALLOWED_ORIGINS` | `*` (temporarily, we'll update this after deploying frontend) |

### Step 5: Deploy

1. Click **"Create Web Service"**
2. Wait for the deployment to complete (5-10 minutes)
3. Once deployed, you'll get a URL like: `https://similarity-checker-backend.onrender.com`
4. **Save this URL** - you'll need it for the frontend!

### Step 6: Test Your Backend

Visit your backend URL and add `/api/health`:
```
https://similarity-checker-backend.onrender.com/api/health
```

You should see:
```json
{
  "success": true,
  "message": "Text Similarity API is running",
  "version": "1.0.0"
}
```

---

## 🎨 Part 2: Deploy Frontend to Vercel

### Step 1: Create Environment Variable File

In your `frontend` directory, create a `.env` file:

```bash
cd frontend
```

Create `.env` with your Render backend URL:
```env
VITE_API_URL=https://similarity-checker-backend.onrender.com
```

> **Note:** Replace with your actual Render URL from Part 1, Step 5

### Step 2: Test Locally (Optional but Recommended)

```bash
npm install
npm run dev
```

Visit `http://localhost:5173` and test the similarity checker to ensure it connects to your deployed backend.

### Step 3: Deploy to Vercel

#### Option A: Using Vercel CLI (Recommended)

1. Install Vercel CLI:
```bash
npm install -g vercel
```

2. Navigate to frontend directory:
```bash
cd frontend
```

3. Deploy:
```bash
vercel
```

4. Follow the prompts:
   - **Set up and deploy?** → Yes
   - **Which scope?** → Your account
   - **Link to existing project?** → No
   - **Project name?** → `similarity-checker` (or your preferred name)
   - **Directory?** → `./` (current directory)
   - **Override settings?** → No

5. Add environment variable:
```bash
vercel env add VITE_API_URL
```
Paste your Render backend URL when prompted.

6. Deploy to production:
```bash
vercel --prod
```

#### Option B: Using Vercel Dashboard

1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Click **"Add New..."** → **"Project"**
3. Import your GitHub repository
4. Configure the project:
   - **Framework Preset:** Vite
   - **Root Directory:** `frontend`
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`
5. Add Environment Variable:
   - Key: `VITE_API_URL`
   - Value: `https://similarity-checker-backend.onrender.com` (your Render URL)
6. Click **"Deploy"**

### Step 4: Get Your Vercel URL

After deployment, you'll get a URL like:
```
https://similarity-checker-xyz123.vercel.app
```

**Save this URL** - you'll need it to update the backend CORS settings!

---

## 🔒 Part 3: Update CORS Settings (Security)

Now that you have your Vercel URL, update the backend to only accept requests from your frontend:

### Step 1: Update Render Environment Variable

1. Go to your Render dashboard
2. Select your `similarity-checker-backend` service
3. Go to **"Environment"** tab
4. Update the `ALLOWED_ORIGINS` variable:
   ```
   https://similarity-checker-xyz123.vercel.app
   ```
   (Replace with your actual Vercel URL)

5. Click **"Save Changes"**
6. Your service will automatically redeploy

### Step 2: Test Multiple Origins (Optional)

If you want to allow multiple domains (e.g., production + staging), use comma-separated values:
```
https://similarity-checker-xyz123.vercel.app,https://similarity-checker-staging.vercel.app
```

---

## ✅ Part 4: Verification

### Test Your Deployed Application

1. Visit your Vercel URL: `https://similarity-checker-xyz123.vercel.app`
2. Enter two sentences:
   - Sentence 1: `I love natural language processing and machine learning`
   - Sentence 2: `Natural language processing is a fascinating field of AI`
3. Click **"Calculate Similarity"**
4. Verify you get results showing similarity score, TF-IDF vectors, etc.

### Check for Issues

If you encounter errors:

1. **CORS Error:**
   - Verify `ALLOWED_ORIGINS` in Render matches your Vercel URL exactly
   - Check browser console for specific error messages

2. **Backend Not Responding:**
   - Check Render logs: Dashboard → Your Service → Logs
   - Verify the health endpoint works: `https://your-backend.onrender.com/api/health`

3. **Frontend Build Errors:**
   - Check Vercel deployment logs
   - Ensure `VITE_API_URL` environment variable is set correctly

---

## 🔄 Future Updates

### Updating Backend

1. Push changes to GitHub:
```bash
git add .
git commit -m "Update backend"
git push origin main
```

2. Render will automatically redeploy

### Updating Frontend

1. Push changes to GitHub:
```bash
git add .
git commit -m "Update frontend"
git push origin main
```

2. Vercel will automatically redeploy

---

## 📊 Monitoring

### Render Monitoring

- **Logs:** Dashboard → Your Service → Logs
- **Metrics:** Dashboard → Your Service → Metrics
- **Health Checks:** Automatic via `/api/health` endpoint

### Vercel Monitoring

- **Deployments:** Dashboard → Your Project → Deployments
- **Analytics:** Dashboard → Your Project → Analytics
- **Logs:** Dashboard → Your Project → Logs

---

## 💰 Free Tier Limits

### Render Free Tier
- ✅ 750 hours/month
- ⚠️ Services spin down after 15 minutes of inactivity
- ⚠️ First request after spin-down may take 30-60 seconds

### Vercel Free Tier
- ✅ 100 GB bandwidth/month
- ✅ Unlimited deployments
- ✅ Automatic HTTPS

---

## 🐛 Troubleshooting

### Backend Takes Long to Respond (First Request)

**Cause:** Render free tier spins down after inactivity

**Solution:** 
- First request will be slow (30-60s)
- Subsequent requests will be fast
- Consider upgrading to paid tier for always-on service

### NLTK Data Not Found Error

**Cause:** NLTK data not downloaded during build

**Solution:** Verify build command includes:
```bash
python -m nltk.downloader punkt stopwords
```

### Environment Variable Not Working

**Cause:** Environment variable not set or typo

**Solution:**
- Vercel: Check Dashboard → Project → Settings → Environment Variables
- Render: Check Dashboard → Service → Environment
- Redeploy after adding/updating variables

---

## 🎉 Success!

Your Text Similarity Checker is now live! Share your Vercel URL with others to showcase your project.

**Your URLs:**
- Frontend: `https://similarity-checker-xyz123.vercel.app`
- Backend API: `https://similarity-checker-backend.onrender.com`

---

## 📚 Additional Resources

- [Vercel Documentation](https://vercel.com/docs)
- [Render Documentation](https://render.com/docs)
- [Vite Environment Variables](https://vitejs.dev/guide/env-and-mode.html)
- [Flask CORS Documentation](https://flask-cors.readthedocs.io/)
