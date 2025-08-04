# Deployment Guide

This guide covers deploying the Excel Parser application to various platforms.

## Prerequisites

- Python 3.8 or higher
- All dependencies installed (`pip install -r requirements.txt`)

## Environment Variables

Set these environment variables for production:

```bash
FLASK_ENV=production
PORT=5000
ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
DEBUG=False
```

## Deployment Options

### 1. Vercel (Recommended for Serverless)

1. Install Vercel CLI:
   ```bash
   npm i -g vercel
   ```

2. Login to Vercel:
   ```bash
   vercel login
   ```

3. Deploy from your project directory:
   ```bash
   vercel
   ```

4. Set environment variables in Vercel dashboard:
   - Go to your project settings
   - Add environment variables:
     - `FLASK_ENV=production`
     - `ALLOWED_ORIGINS=https://your-app.vercel.app`

5. For automatic deployments, connect your GitHub repository to Vercel

**Note**: Vercel uses serverless functions, so files are stored in `/tmp` directory and have execution time limits.

### 2. Heroku

1. Install Heroku CLI and login
2. Create a new Heroku app:
   ```bash
   heroku create your-app-name
   ```
3. Set environment variables:
   ```bash
   heroku config:set FLASK_ENV=production
   heroku config:set ALLOWED_ORIGINS=https://your-app-name.herokuapp.com
   ```
4. Deploy:
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

### 3. Railway

1. Connect your GitHub repository to Railway
2. Set environment variables in Railway dashboard
3. Deploy automatically on push

### 4. DigitalOcean App Platform

1. Connect your GitHub repository
2. Set environment variables
3. Deploy with automatic scaling

### 5. VPS/Server Deployment

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run with Gunicorn:
   ```bash
   gunicorn --bind 0.0.0.0:5000 app:app
   ```

3. For production, use a process manager like systemd or supervisor

### 6. Docker Deployment

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
```

Build and run:
```bash
docker build -t excel-parser .
docker run -p 5000:5000 excel-parser
```

## Security Considerations

1. **CORS**: Update `ALLOWED_ORIGINS` with your actual domain
2. **File Uploads**: Consider implementing additional validation
3. **Rate Limiting**: Add rate limiting for production use
4. **HTTPS**: Always use HTTPS in production
5. **Authentication**: Consider adding authentication if needed

## Monitoring

- Set up logging for production
- Monitor file upload sizes and processing times
- Set up health checks for the `/health` endpoint

## Troubleshooting

- Check logs: `heroku logs --tail` (Heroku)
- Verify environment variables are set correctly
- Ensure the uploads directory has proper permissions
- Test the health endpoint: `curl https://your-app.com/health` 