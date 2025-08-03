# UAT Generator Application

A comprehensive User Acceptance Testing (UAT) generator that converts user stories into detailed test cases and configuration files. This application provides two optimized versions for different deployment environments.

## 🚀 Quick Start

### Windows Version
```bash
# Install dependencies
pip install flask pyyaml psutil

# Run Windows application
python app_windows.py

# Access dashboard
http://127.0.0.1:8000/dashboard
```

### CDSW (Cloudera Data Science Workbench) Version
```bash
# Deploy to CDSW
./cdsw-build.sh

# Access via CDSW application URL
# Port: 8090 (auto-configured)
```

## 📋 Features

### Core Functionality
- **User Story Processing**: Automatically extracts role, need, and value from user stories
- **Test Case Generation**: Creates comprehensive test cases including:
  - Positive test scenarios
  - Negative test scenarios (validation)
  - Security test cases
  - Performance test cases
- **Configuration Generation**: Produces YAML configuration files with:
  - Test data (valid/invalid inputs)
  - Validation rules
  - Security settings
  - Performance criteria
- **Web Dashboard**: Interactive interface for easy UAT generation

### Template-Based Approach
Both applications use intelligent templates and business term standardization to ensure consistent, high-quality output without requiring external AI models.

## 🖥️ Application Versions

### 1. Windows Version (`app_windows.py`)
**Optimized for**: Local development and Windows environments

**Features**:
- Runs on `127.0.0.1:8000` for local development
- Windows-optimized UI with Segoe UI fonts
- System monitoring with psutil integration
- Debug mode enabled for development
- Template-based generation (no external dependencies)

**Usage**:
```python
python app_windows.py
```

### 2. CDSW Version (`app_cdsw.py`)
**Optimized for**: Cloudera Data Science Workbench deployment

**Features**:
- CDSW-compliant port binding (`0.0.0.0:8090`)
- Environment auto-detection
- Production-ready configuration
- CDSW project integration
- Resource monitoring for enterprise environments

**Usage**:
```bash
# Use CDSW build script
./cdsw-build.sh

# Or run directly
python app_cdsw.py
```

## 📊 API Endpoints

### Common Endpoints (Both Versions)

#### Health Check
```
GET /
```
Returns service status and environment information.

#### Dashboard
```
GET /dashboard
```
Interactive web interface for UAT generation.

#### System Status
```
GET /system_status
```
Detailed system monitoring information.

#### Generate UAT
```
POST /generate_uat
Content-Type: application/json

{
  "user_story": "As a registered user, I want to log into the system so that I can access my dashboard."
}
```

**Response**:
```json
{
  "test_cases": "Generated test cases...",
  "configuration": "YAML configuration...",
  "validation_passed": true,
  "quality_score": 0.85,
  "test_case_count": 4,
  "processed_story": {
    "role": "registered user",
    "need": "user_authentication",
    "value": "access dashboard"
  },
  "environment": "windows|cdsw",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

## 🔧 Configuration

### Environment Variables

#### Windows Version
- `PORT`: Application port (default: 8000)
- `DEBUG`: Enable debug mode (default: True)

#### CDSW Version
- `CDSW_APP_PORT`: CDSW application port (default: 8090)
- `CDSW_PROJECT_URL`: Auto-detected CDSW project URL

### Business Term Standardization

Both applications include built-in term standardization:

```python
{
    "login": "user_authentication",
    "admin": "system_administrator",
    "discount coupon": "promotion_code",
    "checkout": "payment_processing",
    "upload": "file_transfer",
    # ... more terms
}
```

## 📝 Example User Stories

### Login Functionality
```
As a registered user, I want to log into the system using my email and password so that I can access my personal dashboard.
```

### File Upload
```
As a content creator, I want to upload files to the system so that I can share documents with my team.
```

### Report Generation
```
As a manager, I want to generate monthly performance reports so that I can analyze team productivity.
```

### Dashboard Access
```
As an analyst, I want to access the analytics dashboard so that I can monitor key business metrics.
```

## 🧪 Generated Test Cases Structure

Each user story generates 4 comprehensive test cases:

1. **Positive Test Case**: Happy path scenario
2. **Negative Test Case**: Input validation testing
3. **Security Test Case**: Authorization and access control
4. **Performance Test Case**: Load and response time testing

### Example Output
```
1. Positive Test Case - User Authentication Success
   - Preconditions: 
     * registered user is authenticated and has appropriate permissions
     * System is accessible and functional
     * Required test data is available
   - Test Steps:
     a) Navigate to the feature/functionality
     b) Execute the primary action: user_authentication
     c) Verify the system response
     d) Confirm the expected outcome is achieved
   - Expected Result: 
     * Action completes successfully
     * access personal dashboard
     * No error messages displayed
     * System state updated appropriately
```

## ⚙️ Configuration File Structure

Generated YAML configurations include:

```yaml
environment: windows_test|cdsw_production
user_role: registered user
feature_under_test: user_authentication
business_value: access personal dashboard
test_data:
  valid_inputs:
    - test_user@
