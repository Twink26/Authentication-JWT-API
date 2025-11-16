# Django JWT Authentication API

A pure backend Django service with JWT-based authentication, role-based access control, and password reset functionality.

## Features

- ✅ User signup and login
- ✅ JWT access and refresh tokens
- ✅ Forgot password (email optional - currently returns token in response)
- ✅ Role-based endpoints (admin/user)
- ✅ Protected endpoints for authenticated users

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file (optional):
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@example.com
```

5. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

7. Run the development server:
```bash
python manage.py runserver
```

## API Endpoints

### Authentication

#### Signup
- **POST** `/api/auth/signup/`
- **Body:**
```json
{
  "email": "user@example.com",
  "username": "username",
  "password": "securepassword123",
  "password2": "securepassword123",
  "first_name": "John",
  "last_name": "Doe"
}
```
- **Response:**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "username",
    "role": "user",
    "first_name": "John",
    "last_name": "Doe",
    "created_at": "2024-01-01T00:00:00Z"
  },
  "tokens": {
    "refresh": "refresh_token_here",
    "access": "access_token_here"
  }
}
```

#### Login
- **POST** `/api/auth/login/`
- **Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```
- **Response:** Same as signup

#### Refresh Token
- **POST** `/api/auth/refresh/`
- **Body:**
```json
{
  "refresh": "refresh_token_here"
}
```
- **Response:**
```json
{
  "access": "new_access_token_here"
}
```

### Password Reset

#### Forgot Password
- **POST** `/api/auth/forgot-password/`
- **Body:**
```json
{
  "email": "user@example.com"
}
```
- **Response:**
```json
{
  "message": "Password reset token generated successfully",
  "token": "reset_token_here",
  "note": "In production, this token will be sent via email"
}
```

#### Reset Password
- **POST** `/api/auth/reset-password/`
- **Body:**
```json
{
  "token": "reset_token_here",
  "new_password": "newpassword123",
  "new_password2": "newpassword123"
}
```

### Protected Endpoints

All protected endpoints require authentication via Bearer token:
```
Authorization: Bearer <access_token>
```

#### Get Profile
- **GET** `/api/auth/profile/`
- **Auth:** Required
- **Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "username",
  "role": "user",
  "first_name": "John",
  "last_name": "Doe",
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### Admin Endpoint
- **GET** `/api/auth/admin/`
- **Auth:** Required (Admin only)

#### User Endpoint
- **GET** `/api/auth/user/`
- **Auth:** Required (Regular user only)

#### Protected Endpoint
- **GET** `/api/auth/protected/`
- **Auth:** Required (Any authenticated user)

## User Roles

- **user**: Regular user role (default)
- **admin**: Administrator role (can be assigned via admin panel or by setting `is_superuser=True`)

## Testing with cURL

### Signup
```bash
curl -X POST http://localhost:8000/api/auth/signup/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "testpass123",
    "password2": "testpass123"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }'
```

### Access Protected Endpoint
```bash
curl -X GET http://localhost:8000/api/auth/profile/ \
  -H "Authorization: Bearer <access_token>"
```

## Notes

- Password reset tokens are currently stored in memory. In production, use Redis or a database.
- Email sending is configured but currently returns the token in the response. Update `forgot_password` view to send emails in production.
- JWT tokens expire after 60 minutes (access) and 7 days (refresh).
- CORS is configured for localhost:3000 and localhost:8000. Update `CORS_ALLOWED_ORIGINS` in settings.py for production.

## Production Considerations

1. Set `DEBUG=False` in production
2. Use a secure `SECRET_KEY`
3. Configure proper email backend for password reset
4. Use Redis or database for password reset tokens
5. Configure proper CORS origins
6. Use environment variables for sensitive data
7. Set up proper database (PostgreSQL recommended)
8. Enable HTTPS
9. Configure proper logging
10. Set up monitoring and error tracking

