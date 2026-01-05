# Superheroes Tracker API

A Flask REST API for tracking superheroes and their superpowers.

## Author
Eugene Otuya

## Description
This API allows you to manage superheroes, their superpowers, and the relationships between them. It provides endpoints to create, read, update heroes, powers, and hero-power associations.

## Features
- **Hero Management**: View all heroes and individual hero details with their powers
- **Power Management**: View all powers, individual power details, and update power descriptions
- **Hero-Power Associations**: Create relationships between heroes and powers with strength levels
- **Email Notifications**: Send email notifications using Flask-Mail
- **Data Validation**: Ensures data integrity with proper validations
- **RESTful API**: Follows REST conventions for all endpoints

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd superheroes_tracker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables for email (optional)**
   ```bash
   export MAIL_USERNAME=your_email@gmail.com
   export MAIL_PASSWORD=your_app_password
   ```

5. **Initialize the database**
   ```bash
   python seed.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

The API will be available at `http://localhost:5000`

## API Endpoints

### Heroes
- `GET /heroes` - Get all heroes
- `GET /heroes/:id` - Get a specific hero with their powers

### Powers
- `GET /powers` - Get all powers
- `GET /powers/:id` - Get a specific power
- `PATCH /powers/:id` - Update a power's description

### Hero Powers
- `POST /hero_powers` - Create a new hero-power association

### Email
- `POST /send-email` - Send a test email

## Data Models

### Hero
- `id`: Integer (Primary Key)
- `name`: String (Hero's real name)
- `super_name`: String (Hero's superhero name)

### Power
- `id`: Integer (Primary Key)
- `name`: String (Power name)
- `description`: String (Power description, min 20 characters)

### HeroPower
- `id`: Integer (Primary Key)
- `strength`: String (Must be 'Strong', 'Weak', or 'Average')
- `hero_id`: Integer (Foreign Key)
- `power_id`: Integer (Foreign Key)

## Validations
- **HeroPower strength**: Must be one of 'Strong', 'Weak', 'Average'
- **Power description**: Must be present and at least 20 characters long

## Testing
Import the provided Postman collection to test all endpoints:
1. Open Postman
2. Click Import
3. Select the `challenge-2-superheroes.postman_collection.json` file
4. Run the collection to test all endpoints

## Technologies Used
- Flask - Web framework
- SQLAlchemy - ORM
- Flask-Migrate - Database migrations
- Flask-Mail - Email functionality
- SQLite - Database

## Support
For support or questions, contact: alvin.otuya@example.com

## License
This project is licensed under the MIT License.