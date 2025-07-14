# Martin Downs Country Club Website

## Overview

This is a static website for Martin Downs Country Club, built as a simple Flask application that serves static HTML, CSS, and JavaScript files. The project is designed to showcase the country club's story, team, and facilities through a modern, responsive web interface.

## User Preferences

Preferred communication style: Simple, everyday language.

## Recent Changes

- **July 14, 2025**: Updated hero section background image from basic green to professional golf course image from Unsplash for better visual appeal across all pages
- **July 14, 2025**: Fixed styling issues with dining pages (Chippers, Catering, Bistro on Green) to ensure consistent display with main page
- **July 14, 2025**: Added comprehensive menu content and South Florida cuisine information to all dining pages

## System Architecture

### Frontend Architecture
- **Static Website**: Single-page application with smooth scrolling navigation
- **Framework**: Pure HTML5, CSS3, and vanilla JavaScript (no frontend frameworks)
- **UI Library**: Bootstrap 5 for responsive grid system and components
- **Styling**: Custom CSS with CSS custom properties for consistent theming
- **Animations**: AOS (Animate On Scroll) library for scroll-based animations
- **Icons**: Font Awesome for iconography
- **Fonts**: Google Fonts (Playfair Display and Open Sans)

### Backend Architecture
- **Framework**: Flask (Python) - minimal setup for serving static files
- **Purpose**: Simple static file server with custom routing for assets
- **Session Management**: Basic session secret configuration
- **Deployment**: Configured for development with debug mode enabled

## Key Components

### 1. Application Server (app.py)
- Minimal Flask application serving as a static file server
- Custom routes for serving the main HTML file and assets
- Environment-based configuration for session secrets

### 2. Frontend Structure
- **Main Page**: Single HTML file (index.html) with navigation to different sections
- **Styling**: Comprehensive CSS with custom properties and responsive design
- **Interactivity**: JavaScript for smooth scrolling, navbar effects, and animations

### 3. Design System
- **Color Palette**: Golf-themed greens and golds with professional appearance
- **Typography**: Elegant serif headings (Playfair Display) with clean sans-serif body text (Open Sans)
- **Layout**: Mobile-first responsive design using Bootstrap grid system
- **Animations**: Scroll-triggered animations for enhanced user experience

## Data Flow

### Static Content Delivery
1. User requests the root URL (`/`)
2. Flask serves the main `index.html` file
3. Browser loads referenced assets (CSS, JS) through the `/assets/<filename>` route
4. All interactions are client-side (smooth scrolling, animations, responsive behavior)

### No Dynamic Data
- No database integration
- No API endpoints for dynamic content
- All content is hardcoded in HTML/CSS/JS files

## External Dependencies

### CDN Resources
- **Bootstrap 5**: UI framework and responsive utilities
- **Font Awesome 6**: Icon library for visual elements
- **Google Fonts**: Typography (Playfair Display, Open Sans)
- **AOS Library**: Scroll-based animation effects

### Python Dependencies
- **Flask**: Web framework for serving static files
- **Standard Library**: OS module for environment variable access

## Deployment Strategy

### Development Environment
- Flask development server with debug mode enabled
- Listens on all interfaces (0.0.0.0) port 5000
- Hot reload enabled for development

### File Organization
- Static assets organized in `/assets` directory
- CSS files in `/assets/css/`
- JavaScript files in `/assets/js/`
- Main HTML file in root directory

### Environment Configuration
- Session secret configurable via `SESSION_SECRET` environment variable
- Fallback to development secret for local development

### Scalability Considerations
- Current setup is suitable for small-scale static content
- For production deployment, consider using a proper web server (nginx/Apache) or static hosting platform
- Assets could be moved to CDN for better performance at scale