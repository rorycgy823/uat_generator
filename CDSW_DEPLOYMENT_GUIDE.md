# UAT Generator - CDSW Deployment Guide

## Overview
This guide provides step-by-step instructions for deploying the UAT Generator application in Cloudera Data Science Workbench (CDSW) environment.

## Prerequisites
- Access to CDSW environment
- Python 3.8 or higher
- Basic understanding of CDSW project management

## Quick Deployment Steps

### 1. Create New CDSW Project
1. Log into your CDSW environment
2. Click "New Project"
3. Choose "Upload" or "Git" option
4. Upload all project files or clone from repository

### 2. Project Structure
Ensure your project contains these essential files:
```
uat-generator-app/
├── app_cdsw.py              # Main CDSW application
├── requirements.txt         # Python dependencies
├── cdsw-build.sh           # Build script
├── test_cdsw.py            # Test suite
├── .cdsw-project.yml       # CDSW configuration
├── README.md               # Documentation
└── CDSW_DEPLOYMENT_GUIDE.md # This guide
```

### 3. Install Dependencies
Run the build script to set up the environment:
```bash
chmod +x cdsw-build.sh
./cdsw-build.sh
```

Or manually install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Start the Application
Launch the UAT Generator:
```bash
python app_cdsw.py
```

### 5. Access the Dashboard
- **Internal URL**: `http://127.0.0.1:8090/dashboard`
- **CDSW Public URL**: Use the URL provided by CDSW (typically includes your project ID)

## Configuration

### Environment Variables
The application uses these CDSW-specific environment variables:
- `CDSW_APP_PORT`: Application port (default: 8090)
- `CDSW_PUBLIC_PORT`: Public access port (default: 8090)
- `FLASK_ENV`: Flask environment (set to 'production' for CDSW)

### Resource Allocation
Recommended CDSW resource settings:
- **CPU**: 1-2 cores
- **Memory**: 2-4 GB
- **Storage**: 1 GB (minimal requirements)

## Testing

### Run Test Suite
Execute the CDSW-specific test suite:
```bash
python test_cdsw.py
```

### Manual Testing
1. **Health Check**: Visit `/` endpoint
2. **Dashboard**: Access `/dashboard` 
3. **API Test**: POST to `/generate_uat` with sample user story
4. **System Status**: Check `/system_status`

## API Endpoints

### Health Check
```bash
GET /
```
Returns service health and environment information.

### Generate UAT
```bash
POST /generate_uat
Content-Type: application/json

{
  "user_story": "As a data scientist, I want to upload CSV files so that I can analyze data."
}
```

### System Status
```bash
GET /system_status
```
Returns system resource usage and operational metrics.

### Dashboard
```bash
GET /dashboard
```
Web interface for interactive UAT generation.

## Sample User Stories

### Data Science Workflows
```
As a data scientist, I want to upload CSV files to the platform so that I can analyze customer behavior patterns.
```

### Authentication
```
As a registered user, I want to log into the system using my email and password so that I can access my personal dashboard.
```

### Reporting
```
As a manager, I want to generate monthly performance reports so that I can analyze team productivity.
```

### File Management
```
As a content creator, I want to upload files to the system so that I can share documents with my team.
```

## Troubleshooting

### Common Issues

#### Port Already in Use
```bash
# Check if port 8090 is in use
netstat -tulpn | grep 8090

# Kill existing process if needed
pkill -f app_cdsw.py
```

#### Memory Issues
- Reduce concurrent requests
- Check CDSW resource allocation
- Monitor memory usage via `/system_status`

#### Permission Errors
```bash
# Fix file permissions
chmod +x app_cdsw.py
chmod +x cdsw-build.sh
chmod +x test_cdsw.py
```

#### Import Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Verify installation
python -c "import flask, yaml, psutil; print('All dependencies OK')"
```

### CDSW-Specific Issues

#### Application Not Starting
1. Check CDSW logs in the project interface
2. Verify resource allocation
3. Ensure all files are uploaded correctly
4. Check `.cdsw-project.yml` configuration

#### Dashboard Not Accessible
1. Verify the application is running
2. Check CDSW public URL configuration
3. Ensure port 8090 is properly exposed
4. Test internal URL first: `http://127.0.0.1:8090/dashboard`

#### Slow Performance
1. Increase CPU/memory allocation in CDSW
2. Check system resource usage
3. Monitor concurrent user load
4. Consider scaling to multiple instances

## Production Deployment

### Security Considerations
- Enable CDSW authentication if required
- Configure proper access controls
- Monitor application logs
- Set up health check monitoring

### Scaling
- Use CDSW's built-in scaling features
- Monitor resource usage patterns
- Consider load balancing for high traffic

### Monitoring
- Set up CDSW monitoring dashboards
- Configure alerts for resource usage
- Monitor application health endpoints
- Track UAT generation metrics

## Support

### Logs and Debugging
- CDSW application logs: Available in project interface
- Application logs: Console output from `python app_cdsw.py`
- Error tracking: Check `/system_status` endpoint

### Performance Metrics
- Response times: Monitor via test suite
- Resource usage: Available in CDSW interface
- Success rates: Track via application logs

### Contact Information
For technical support:
1. Check CDSW documentation
2. Review application logs
3. Run diagnostic tests: `python test_cdsw.py`
4. Contact your CDSW administrator

## Version History
- **v1.0.0**: Initial CDSW deployment
  - Template-based UAT generation
  - Web dashboard interface
  - REST API endpoints
  - CDSW optimization

## License
Internal use only. Proprietary software for enterprise deployment.
