# 🚀 QUICK START GUIDE

**Get the AI CRM running in 5 minutes!**

---

## Step 1: Get Groq API Key (2 min)

1. Go to: https://console.groq.com
2. Sign up (free)
3. Create API key
4. Copy the key

---

## Step 2: Configure Environment (1 min)

Open `backend/.env` and add your API key:

```env
GROQ_API_KEY=your_api_key_here
MODEL_NAME=llama-3.3-70b-versatile
GROQ_FALLBACK_MODEL=llama-3.3-70b-versatile
```

---

## Step 3: Start Services (1 min)

### On Windows:
```bash
setup.bat
```

### On Mac/Linux:
```bash
chmod +x setup.sh
./setup.sh
```

### Or manually:
```bash
docker-compose up -d
```

---

## Step 4: Access the App (1 min)

Open browser: **http://localhost:5173**

---

## ✅ You're Done!

Try this message in the chat:

```
I met with Dr. Smith today and discussed Product X. Sentiment was positive.
```

Watch the form populate automatically! 🎉

---

## Next Steps

- 📖 Read [README.md](README.md) for full documentation
- 🎬 Watch [demo-script.md](demo-script.md) for presentation guide
- 🧪 Check [SAMPLE_PROMPTS.md](SAMPLE_PROMPTS.md) for example prompts
- 🌐 View [API_DOCS.md](API_DOCS.md) for API reference

---

## Troubleshooting

**Port already in use?**
```bash
docker-compose down
docker-compose up -d
```

**Can't connect to backend?**
```bash
curl http://localhost:8000/health
```

**Database error?**
```bash
docker-compose logs db
```

**Rate limited?**
- Free Groq: 30 requests/minute
- Wait 1-2 minutes and try again

---

## Key Features

✅ **AI Form Population** - No manual data entry  
✅ **5 LangGraph Tools** - Log, Edit, Clear, Save, Summarize  
✅ **Production Ready** - Docker, PostgreSQL, validation  
✅ **Modern Stack** - React, FastAPI, LangGraph, Groq  

---

## Support

- Backend API: http://localhost:8000/docs (Swagger UI)
- Check logs: `docker-compose logs -f`
- Errors appear in chat interface

---

**Happy CRMing!** 🏥✨
