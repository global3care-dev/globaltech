"""
SOLARIAN - Solar Energy Installation Website
Built with Flask and Bootstrap
"""

from flask import Flask, render_template, request, jsonify, session
from datetime import datetime
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = 'solarian-solar-secret-2026'

# Add enumerate to Jinja2 globals
app.jinja_env.globals.update(enumerate=enumerate)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Solar installation data
QUOTATIONS = {
    'tata_6kw': {
        'title': 'TATA 6KW Solar Installation',
        'capacity': '6KW',
        'inverter': 'SUNGROW Single Phase',
        'panels_count': 16,
        'panel_wattage': '375W each',
        'price': '₹3,50,000',
        'features': [
            'Grid-Tied System',
            'TESLA Lithium Battery Compatible',
            'Net Metering Ready',
            'Monitoring System Included',
            '25-Year Panel Warranty',
            '10-Year Inverter Warranty'
        ],
        'includes': [
            'Solar Panels (6KW)',
            'SUNGROW Inverter',
            'AC-DC Disconnect Switches',
            'Wiring & Connectors',
            'Roof Mounting Structure',
            'Monitoring Device',
            'Installation Labor'
        ]
    }
}

GALLERY_ITEMS = [
    {
        'id': 1,
        'title': '6KW Rooftop Installation',
        'description': 'Complete rooftop solar panel installation with SUNGROW inverter',
        'image': 'solar_roof_1.jpg',
        'capacity': '6KW'
    },
    {
        'id': 2,
        'title': 'Solar Panel Array',
        'description': 'Multi-directional solar panels installation',
        'image': 'solar_array.jpg',
        'capacity': '6KW'
    },
    {
        'id': 3,
        'title': 'Inverter & Control Panel',
        'description': 'SUNGROW single phase inverter with ACDB setup',
        'image': 'inverter_panel.jpg',
        'capacity': '6KW'
    },
    {
        'id': 4,
        'title': 'Smart Metering System',
        'description': 'Genius smart meter for power monitoring and net metering',
        'image': 'smart_meter.jpg',
        'capacity': '3 Phase'
    },
    {
        'id': 5,
        'title': 'Cable Management',
        'description': 'Professional cable ducting and management system',
        'image': 'cable_mgmt.jpg',
        'capacity': '6KW'
    },
    {
        'id': 6,
        'title': 'Rooftop Layout',
        'description': 'Optimized panel placement for maximum sun exposure',
        'image': 'rooftop_layout.jpg',
        'capacity': '6KW'
    }
]

# Authentication decorator for admin pages
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def home():
    """Home page with hero section"""
    return render_template('index.html', gallery=GALLERY_ITEMS[:3])

@app.route('/services')
def services():
    """Services page"""
    services_list = [
        {
            'icon': '☀️',
            'title': 'Solar Installation',
            'description': 'Professional installation of grid-tied and off-grid solar systems'
        },
        {
            'icon': '🔧',
            'title': 'System Design',
            'description': 'Custom solar system design based on energy requirements'
        },
        {
            'icon': '📊',
            'title': 'Monitoring',
            'description': 'Real-time monitoring and performance tracking system'
        },
        {
            'icon': '💰',
            'title': 'Cost Savings',
            'description': 'Maximize ROI with net metering and government subsidies'
        },
        {
            'icon': '🛡️',
            'title': 'Maintenance',
            'description': 'Regular maintenance and technical support services'
        },
        {
            'icon': '⚡',
            'title': 'Battery Storage',
            'description': 'Tesla & other battery storage integration options'
        }
    ]
    return render_template('services.html', services=services_list)

@app.route('/quotations')
def quotations():
    """Quotations and pricing page"""
    return render_template('quotations.html', quotations=QUOTATIONS)

@app.route('/gallery')
def gallery():
    """Photo gallery page"""
    return render_template('gallery.html', gallery=GALLERY_ITEMS)

@app.route('/about')
def about():
    """About page"""
    team_members = [
        {
            'name': 'Nrajen',
            'role': 'Technical Director',
            'experience': '8+ years in solar installations'
        },
        {
            'name': 'Mano',
            'role': 'Project Manager',
            'experience': '6+ years in solar projects'
        },
        {
            'name': 'Team',
            'role': 'Certified Installers',
            'experience': 'Professional & dedicated team'
        }
    ]
    return render_template('about.html', team=team_members)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page"""
    if request.method == 'POST':
        data = request.get_json()
        # Store contact form data (can be saved to database)
        contact_info = {
            'name': data.get('name'),
            'email': data.get('email'),
            'phone': data.get('phone'),
            'message': data.get('message'),
            'timestamp': datetime.now().isoformat()
        }
        # TODO: Save to database or send email
        return jsonify({'status': 'success', 'message': 'We will contact you soon!'})
    
    return render_template('contact.html')

# Admin Pages
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        # Simple authentication (use proper auth in production)
        if username == 'admin' and password == 'solarian@2026':
            session['admin_logged_in'] = True
            session['admin_user'] = username
            return jsonify({'status': 'success', 'redirect': '/admin/whatsapp'})
        else:
            return jsonify({'status': 'error', 'message': 'Invalid credentials'}), 401
    
    return render_template('admin_login.html')

@app.route('/admin/whatsapp')
def admin_whatsapp():
    """Internal WhatsApp messaging admin page"""
    if 'admin_logged_in' not in session:
        return render_template('admin_login.html')
    
    return render_template('admin_whatsapp.html')

@app.route('/admin/send-whatsapp', methods=['POST'])
@login_required
def send_whatsapp():
    """Send WhatsApp message to group (API endpoint)"""
    data = request.get_json()
    
    # WhatsApp integration using Twilio or similar service
    # This is a placeholder - implement with actual WhatsApp API
    message = data.get('message')
    group_id = data.get('group_id', 'solarian_team')
    
    try:
        # TODO: Integrate with WhatsApp API (Twilio, Wati, etc.)
        response = {
            'status': 'success',
            'message': f'Message sent to {group_id}',
            'timestamp': datetime.now().isoformat(),
            'content': message
        }
        return jsonify(response)
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/admin/logout')
def admin_logout():
    """Logout admin session"""
    session.clear()
    return render_template('admin_login.html')

@app.errorhandler(404)
def page_not_found(e):
    """404 error handler"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """500 error handler"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
