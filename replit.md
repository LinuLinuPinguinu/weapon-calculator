# Overview

This is a Flask-based web application that provides calculation tools for weapons and drugs, featuring user authentication and an admin panel. The application is designed in Romanian and includes a registration key system to control user access. It provides specialized calculators for gaming or roleplay scenarios, with support for weapons pricing, attachments, and related calculations.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap 5 for responsive UI
- **Static Assets**: Organized CSS and JavaScript files for styling and client-side functionality
- **Multi-language Support**: Romanian language interface throughout the application
- **Responsive Design**: Mobile-friendly layout with fixed background imagery

## Backend Architecture
- **Framework**: Flask web framework with modular route organization
- **Authentication System**: Session-based authentication with decorator patterns for access control
- **Data Storage**: PostgreSQL database with SQLAlchemy ORM for persistent data storage
- **Security**: Password hashing using Werkzeug security utilities, CSRF protection via session secrets
- **Authorization Levels**: Two-tier access system (regular users and administrators)

## Core Components
- **Route Management**: Separated into dedicated routes.py module for clean organization
- **Authentication Module**: Comprehensive auth.py handling login, registration, and access control
- **Data Layer**: Centralized data.py containing all application data and generation utilities
- **Calculator Logic**: Specialized calculation engines for weapons and drugs with complex pricing algorithms

## Key Design Patterns
- **Decorator Pattern**: Used for authentication and authorization requirements (@login_required, @admin_required)
- **Session Management**: Flask sessions for maintaining user state across requests
- **Modular Organization**: Clear separation of concerns across multiple Python modules
- **Template Inheritance**: Base template system for consistent UI structure

## Security Features
- **Registration Key System**: Controlled user registration through pre-generated keys
- **Password Hashing**: Secure password storage using Werkzeug's generate_password_hash
- **Session Security**: Configurable session secrets with environment variable support
- **Access Control**: Role-based access with admin-only areas and user-specific content

# External Dependencies

## Python Packages
- **Flask**: Web framework for application structure and routing
- **Werkzeug**: Security utilities for password hashing and proxy handling
- **Secrets**: Cryptographically secure random key generation
- **String**: Text processing utilities for key generation

## Frontend Libraries
- **Bootstrap 5**: CSS framework for responsive design and UI components
- **Custom CSS**: Application-specific styling with gaming/roleplay theme
- **JavaScript**: Client-side calculator functionality and admin panel interactions

## Development Dependencies
- **Logging**: Built-in Python logging for debugging and monitoring
- **Environment Variables**: Configuration management for sensitive data like session secrets

## Static Resources
- **External Images**: Background imagery hosted on imgur.com for visual theming
- **Custom Styling**: Application-specific CSS for dark theme and gaming aesthetics

## Recent Changes (Updated August 2025)
- **Railway Deployment Ready**: Created deployment configuration for free 24/7 hosting on Railway.app with PostgreSQL
- **Cloud Hosting Support**: Added railway.json, Procfile, and optimized main.py for serverless deployment
- **Admin Panel Fix**: Resolved "Internal Server Error" by correcting URL routing in templates
- **JavaScript Fix**: Resolved duplicate variable declaration error in calculator.js
- **Local Deployment Support**: Added XAMPP/MySQL configuration files (app_local.py, main_local.py) for local PC deployment
- **Weapon Data Correction**: Updated weapons data to match exact specifications from original HTML file
- **Auto-initialization**: Database tables and default data (admin user + registration keys) are created automatically on first run

## Deployment Options
- **Railway.app (24/7)**: Free hosting up to $5 credit monthly with PostgreSQL included - RECOMMENDED
- **Local PC**: XAMPP with MySQL using provided local configuration files  
- **Replit Reserved VM**: $10/month for dedicated hosting
- **Render.com/Fly.io**: Alternative free hosting platforms with similar setup