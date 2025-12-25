# Café Fausse Web App

A modern web application for a fictional café, built with React, TypeScript, and Tailwind CSS.

## Solution Overview

This project implements a full-stack café website featuring:

### Frontend
- React with TypeScript for type safety
- shadcn-ui components for modern UI
- Tailwind CSS for responsive styling
- Vite for fast development and building
- React Router for navigation

### Backend
- Flask REST API with Python
- PostgreSQL database for data persistence
- Email notifications using Flask-Mail
- CORS enabled for frontend integration
- Session-based authentication

## How to Run Locally

### Prerequisites
- Node.js (recommended: install with [nvm](https://github.com/nvm-sh/nvm#installing-and-updating))
- Python 3.8+
- PostgreSQL database
- npm

### Frontend Setup

```sh
# Clone the repository
git clone <YOUR_GIT_URL>

# Navigate to project directory
cd Cafe-Fausse-Web-App

# Install frontend dependencies
npm i

# Start frontend development server
npm run dev
```

Frontend will be available at `https://cafe-fausse-web-app-3mc2.vercel.app/`

### Backend Setup

```sh
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# Install backend dependencies
pip install -r requirements.txt

# Set up environment variables
# Create .env file with database and email configuration

# Start backend server
python app.py
flask run
```

Backend API will be available at `http://localhost:5000`

## AI Tooling Used

**Lovable** was used to generate the initial codebase:
- Generated the complete React application structure with TypeScript and Tailwind CSS given the SRS document
- Created all base components and styling
- Provided a solid foundation for the café website

**Amazon Q Developer** was used for post-clone development:
- **Code Updates**: Made targeted improvements and additions to existing components
- **Problem Solving**: Helped debug issues and optimize code after cloning from remote
- **Best Practices**: Provided guidance on code refinements and TypeScript usage
- **What Worked Well**: Seamless transition from Lovable-generated code to local development with intelligent code suggestions

## Deployment

*Currently runs locally and remotely*

## Development Options

## Technologies Used

### Frontend
- React 18 with TypeScript
- Vite for build tooling
- shadcn-ui component library
- Tailwind CSS for styling
- React Router for navigation

### Backend
- Flask (Python web framework)
- PostgreSQL database
- psycopg2 for database connectivity
- Flask-Mail for email notifications
- Flask-CORS for cross-origin requests
- python-dotenv for environment management

### Development Options

**Use your preferred IDE**

Clone this repo and work locally with both frontend and backend running simultaneously.

**Edit directly in GitHub**

- Navigate to desired files and click the "Edit" button
- Make changes and commit directly

**Use GitHub Codespaces**

- Click "Code" → "Codespaces" → "New codespace"
- Full development environment in the browser



