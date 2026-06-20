# SOLARIAN Logo Setup Instructions

## Logo Files

Your SOLARIAN logo provided has been included. To display it correctly:

### Option 1: Use Provided PNG Logo (Recommended)
1. Save your SOLARIAN logo PNG image as: `static/images/solarian-logo.png`
2. Update the navbar in `templates/base.html` to load the PNG:
```html
<img src="{{ url_for('static', filename='images/solarian-logo.png') }}" alt="SOLARIAN" height="50">
```

### Option 2: Use SVG Fallback
If PNG is not available, the website will use: `static/images/solarian-logo.svg`

### Current Logo Location
- SVG: `solarian/static/images/solarian-logo.svg`
- PNG: Place your SOLARIAN_logo.png file in `solarian/static/images/`

## Logo Specifications

**Recommended Dimensions:**
- Width: 200-300px (PNG)
- Height: 50-60px (navbar)
- Background: Transparent PNG recommended
- Format: PNG with transparency

**File Size:**
- Keep under 100KB
- Recommended: 50KB or less

## Using Your Logo

The logo you provided shows:
- **Green text:** "SOLARIAN"
- **Red tagline:** "Shine Bright Save Big"
- **Icons:** House with solar panels and buildings

This design perfectly matches the professional website template created!

## Integration

The website is already configured to:
1. Display logo in navbar header
2. Show tagline "Shine Bright Save Big" below brand name
3. Use green (#2ecc71) and red (#e74c3c) colors from your logo
4. Professional Tata-style layout matching your branding

To use your actual PNG logo:
1. Copy `SOLARIAN_logo.png` to `solarian/static/images/`
2. Rename to `solarian-logo.png` if needed
3. The website will automatically use it
