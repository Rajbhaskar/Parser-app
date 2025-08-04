# Vercel Deployment Guide

This guide provides step-by-step instructions for deploying your Flask Excel Parser app to Vercel.

## Prerequisites

- Node.js installed (for Vercel CLI)
- Git repository with your code
- Vercel account (free at vercel.com)

## Step 1: Install Vercel CLI

```bash
npm install -g vercel
```

## Step 2: Login to Vercel

```bash
vercel login
```

Follow the prompts to authenticate with your Vercel account.

## Step 3: Deploy Your App

1. Navigate to your project directory:
   ```bash
   cd /path/to/your/parser/project
   ```

2. Deploy to Vercel:
   ```bash
   vercel
   ```

3. Follow the prompts:
   - Set up and deploy: `Y`
   - Which scope: Select your account
   - Link to existing project: `N`
   - Project name: `excel-parser` (or your preferred name)
   - Directory: `./` (current directory)
   - Override settings: `N`

## Step 4: Configure Environment Variables

1. Go to your Vercel dashboard: https://vercel.com/dashboard
2. Select your deployed project
3. Go to Settings → Environment Variables
4. Add the following variables:

   ```
   FLASK_ENV=production
   ALLOWED_ORIGINS=https://your-app-name.vercel.app
   ```

5. Click "Save" and redeploy your app

## Step 5: Test Your Deployment

1. Visit your app URL (provided by Vercel)
2. Test the health endpoint: `https://your-app.vercel.app/health`
3. Test file upload functionality

## Important Vercel Considerations

### File System Limitations
- Vercel uses serverless functions with read-only filesystem
- Files are stored in `/tmp` directory (temporary storage)
- Files are automatically cleaned up after function execution

### Execution Time Limits
- Hobby plan: 10 seconds
- Pro plan: 60 seconds
- Enterprise plan: 900 seconds

### Memory Limits
- Hobby plan: 1024 MB
- Pro plan: 3008 MB
- Enterprise plan: 3008 MB

### File Size Limits
- Request body: 4.5 MB (hobby), 32 MB (pro)
- Response body: 4.5 MB (hobby), 32 MB (pro)

## Automatic Deployments

To enable automatic deployments from GitHub:

1. Go to your Vercel dashboard
2. Click "Import Project"
3. Connect your GitHub repository
4. Configure build settings:
   - Framework Preset: Other
   - Build Command: Leave empty
   - Output Directory: Leave empty
   - Install Command: `pip install -r requirements.txt`

## Custom Domain (Optional)

1. Go to your project settings in Vercel dashboard
2. Navigate to "Domains"
3. Add your custom domain
4. Update `ALLOWED_ORIGINS` environment variable with your custom domain

## Troubleshooting

### Common Issues

1. **Import errors**: Make sure all dependencies are in `requirements.txt`
2. **File upload failures**: Check file size limits and `/tmp` directory usage
3. **CORS errors**: Verify `ALLOWED_ORIGINS` environment variable is set correctly
4. **Timeout errors**: Optimize your code for serverless execution time limits

### Debugging

1. Check Vercel function logs in the dashboard
2. Use the health endpoint to verify deployment
3. Test locally with `vercel dev` before deploying

### Performance Optimization

1. Minimize file processing time
2. Use efficient pandas operations
3. Consider breaking large files into smaller chunks
4. Implement proper error handling for timeouts

## Local Development with Vercel

Test your app locally before deploying:

```bash
vercel dev
```

This will run your app locally with Vercel's serverless environment.

## Monitoring

- Use Vercel Analytics (Pro plan)
- Monitor function execution times
- Set up alerts for errors
- Track file upload success rates

Your Excel Parser app is now ready for Vercel deployment! 🚀 